"""Dải cáp LineVue: Qwen3-VL tìm box "the cable" → SAM 3 (tracker, box prompt) → mask → khung cắt (ALN-EXP-019 §3.2, D4-b QĐ 91).

Chép có chọn lọc từ LVL (SO_KE_THUA): `scripts/linevue_cable_mask.py` (PROMPT, nới 12 px, lề 16 px, 3 cờ) ·
`src/lvl/vlm_run.py` (`load`, `ask`, `parse` thang rel1000, `release`) · `src/lvl/sam3_run.py` (`Sam3TrackerSegmenter` nhánh box,
luật chọn mask iou_scores cao nhất, POSTPROCESS). Sửa: model nạp từ thư mục `models/` của AutoLine (không tải mạng); bỏ nhánh
point / combo, RoleGuard, ghi crop / bgfill — E1 chỉ cần mask + `crop_xyxy`; thêm `crop_edge_risk` (README §3.2).
"""
import json
import time

import numpy as np

PROMPT = ('Locate the power cable (the thick braided metal wire) in this image. '
          'Output a JSON list only: [{"bbox_2d": [x1, y1, x2, y2], "label": "cable"}].')
POSTPROCESS = {"mask_threshold": 0.0, "binarize": True}


# ---------------------------------------------------------------- hàm thuần (có test)
def parse_rel1000(raw, W, H):
    """Chuỗi trả về của Qwen → [(x, y, w, h)] pixel ảnh gốc; None nếu không đọc được ([] = model nói không có)."""
    s, e = raw.find("["), raw.rfind("]") + 1
    if s < 0 or e <= s:
        return [] if "none" in raw.lower() or raw.strip() in ("", "[]") else None
    try:
        items = json.loads(raw[s:e])
    except ValueError:
        return None
    out = []
    for it in items if isinstance(items, list) else []:
        b = it.get("bbox_2d") if isinstance(it, dict) else None
        if not b or len(b) != 4:
            continue
        try:
            x1, y1, x2, y2 = (float(v) for v in b)
        except (TypeError, ValueError):
            continue
        x1, x2, y1, y2 = max(0, x1 * W / 1000), min(W, x2 * W / 1000), max(0, y1 * H / 1000), min(H, y2 * H / 1000)
        if x2 > x1 and y2 > y1:
            out.append((x1, y1, x2 - x1, y2 - y1))
    return out


def box_cap(dets):
    """Box "cáp" = box cao nhất (cáp LineVue chạy dọc hết ảnh) — như LVL. Không có → None."""
    return max(dets, key=lambda b: b[3], default=None) if dets else None


def gian(mask, px):
    """Nới mask bằng đĩa bán kính `px` (LVL: cv2.dilate MORPH_ELLIPSE)."""
    import cv2
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * px + 1, 2 * px + 1))
    return cv2.dilate(mask.astype(np.uint8), k) > 0


def khung_cat(mask, le_px):
    """Mask đã nới → crop_xyxy [x1, y1, x2, y2) có lề, kẹp trong ảnh; mask rỗng → None."""
    ys, xs = np.nonzero(mask)
    if not len(xs):
        return None
    H, W = mask.shape
    return [int(max(0, xs.min() - le_px)), int(max(0, ys.min() - le_px)),
            int(min(W, xs.max() + 1 + le_px)), int(min(H, ys.max() + 1 + le_px))]


def co_chat_luong(frac, iou, cfg):
    return (["mask_lt_1pct"] if frac < cfg["co_mask_min"] else []) + (["mask_gt_40pct"] if frac > cfg["co_mask_max"] else []) \
        + ([f"sam3_iou_lt_{cfg['co_iou_min']}"] if iou < cfg["co_iou_min"] else [])


def crop_edge_risk(mask, crop, boxes_xywh):
    """README §3.2: mask chạm biên crop · box tham chiếu bị crop cắt (phần ngoài crop > 0). -> {mask_cham_bien, box_bi_cat: [chỉ số]}."""
    x1, y1, x2, y2 = crop
    H, W = mask.shape
    cham = bool(mask[:, x1].any() and x1 > 0 or mask[:, x2 - 1].any() and x2 < W
                or mask[y1, :].any() and y1 > 0 or mask[y2 - 1, :].any() and y2 < H)
    cat = []
    for i, (bx, by, bw, bh) in enumerate(boxes_xywh):
        bx1, by1, bx2, by2 = max(0, bx), max(0, by), min(W, bx + bw), min(H, by + bh)   # phần ngoài ảnh không tính là crop cắt
        if bx1 < x1 or by1 < y1 or bx2 > x2 or by2 > y2:
            cat.append(i)
    return {"mask_cham_bien": cham, "box_bi_cat": cat}


# ---------------------------------------------------------------- model (GPU)
class Qwen:
    def __init__(self, model_dir, max_pixels, max_new_tokens):
        import torch
        from transformers import AutoModelForImageTextToText, AutoProcessor
        self.torch = torch
        self.model = AutoModelForImageTextToText.from_pretrained(str(model_dir), dtype=torch.float16, device_map="cuda:0").eval()
        self.proc = AutoProcessor.from_pretrained(str(model_dir))
        if max_pixels:
            self.proc.image_processor.size = {"shortest_edge": self.proc.image_processor.size.get("shortest_edge", 65536),
                                              "longest_edge": int(max_pixels)}
        self.max_new_tokens = max_new_tokens

    def ask(self, img, text=PROMPT):
        torch = self.torch
        msgs = [{"role": "user", "content": [{"type": "image", "image": img}, {"type": "text", "text": text}]}]
        inp = self.proc.apply_chat_template(msgs, add_generation_prompt=True, tokenize=True, return_dict=True,
                                            return_tensors="pt").to(self.model.device)
        t = time.time()
        with torch.inference_mode():
            out = self.model.generate(**inp, do_sample=False, max_new_tokens=self.max_new_tokens)
        raw = self.proc.decode(out[0][inp["input_ids"].shape[1]:], skip_special_tokens=True)
        del inp, out
        torch.cuda.empty_cache()
        return {"raw": raw, "sec": round(time.time() - t, 3)}

    def close(self):
        import gc
        del self.model, self.proc
        gc.collect()
        self.torch.cuda.empty_cache()


class Sam3Box:
    """SAM 3 tracker, 1 box → 1 mask (multimask_output=False); nhiều mask → chọn iou_scores cao nhất (luật cố định)."""

    def __init__(self, model_dir):
        import torch
        from transformers import Sam3TrackerModel, Sam3TrackerProcessor
        self.torch = torch
        self.proc = Sam3TrackerProcessor.from_pretrained(str(model_dir))
        self.model = Sam3TrackerModel.from_pretrained(str(model_dir), dtype=torch.float16).to("cuda").eval()

    def segment(self, img, xyxy):
        torch = self.torch
        pv = self.proc(images=img, return_tensors="pt")
        with torch.no_grad():
            emb = self.model.get_image_embeddings(pv["pixel_values"].to("cuda", torch.float16))
        orig = pv["original_sizes"].tolist()
        inp = self.proc(input_boxes=[[list(map(float, xyxy))]], original_sizes=orig, return_tensors="pt")
        with torch.no_grad():
            out = self.model(image_embeddings=emb, input_boxes=inp["input_boxes"].to("cuda", torch.float16), multimask_output=False)
        masks = self.proc.post_process_masks(out.pred_masks.float().cpu(), orig, mask_threshold=POSTPROCESS["mask_threshold"],
                                             binarize=POSTPROCESS["binarize"])[0][0].numpy().astype(bool)   # (k, H, W)
        scores = out.iou_scores[0, 0].float().cpu().numpy().ravel()
        j = int(np.argmax(scores))
        return masks[j], float(scores[j])

    def vram_mb(self):
        return round(self.torch.cuda.max_memory_allocated() / 2**20)

    def close(self):
        import gc
        del self.model, self.proc
        gc.collect()
        self.torch.cuda.empty_cache()
