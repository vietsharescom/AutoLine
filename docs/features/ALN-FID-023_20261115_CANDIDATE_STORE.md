# ALN-FID-023 — Candidate Store: mọi nguồn ứng viên (RF · pixel · GPT Discovery) · `candidate_id` · lineage · 5 loại box · không xoá
ID: ALN-FID-023 | Version: v0.1 | Status: DRAFT | Date: 2026-11-15
Truy vết: SRS-KT-003 | Bước pipeline: 8 · lưu đồ kiến trúc v1.5 ô 10–13 · TASK v0.2 **T03** · nền cho **T28b** (QĐ 332)
Owner: Andy Phan | Author: Claude AutoLine | Làm ở: (chưa code) dự kiến `src/autoline/candidate_store.py` · `configs/candidate_store.yaml` · `tests/test_candidate_store.py` · bộ chuyển nháp B `scripts/stage1_lo.py` → Store
Dự án: AutoLine · Căn cứ: QĐ 311 (nháp B: không xoá box, box ngoài top-7 lưu "xem thêm") · QĐ 313 (5 loại box tách tên) · QĐ 316 mục 6 (không REJECT) · QĐ 319 (mọi nguồn cùng chạy) · QĐ 327 mục 8 (lineage + `gold_lock`) · TASK §6d vấn đề 3 (lineage pixel / GPT) · Andy Tin #1599 (không chặn box)

## 1. Mục tiêu
Một kho **duy nhất** chứa mọi ứng viên vết của mọi nguồn, để: (a) **không box nào biến mất** — lọc / gộp / ngoài top-k chỉ đổi trạng thái hiển thị, có lý do; (b) mỗi ứng viên **truy được về nguồn** (model / prompt / tham số / phiên bản) và về **ảnh gốc + vai trò dữ liệu**; (c) cổng VLM (FID-026) và Feature Engine (FID-024) đọc cùng một giao diện; (d) ứng viên trên ảnh Gold **không bao giờ** đi vào train / tune / prompt / RAG.

## 2. Phạm vi
**Làm:** schema bản ghi ứng viên · `candidate_id` ổn định · 5 loại box · gộp trùng có ghi · trạng thái hiển thị + lý do (không xoá) · lineage nguồn + kế thừa `split_role` / `prior_exposure` từ manifest V3.1 · chặn xuất Gold · giao diện đọc / ghi · bộ chuyển đầu ra **nháp B hiện hành** vào Store.
**Không làm:** chạy RF / pixel / GPT (nguồn tự chạy, Store chỉ nhận) · đo đặc tính (FID-024, theo `feature_id` [Sổ đặc tính](../records/references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx)) · gọi tên (FID-026) · trang người xác nhận (FID-022) · sinh nhãn train (FID-027).

## 3. Thiết kế

### 3.1 Bản ghi ứng viên
| Trường | Nghĩa |
|---|---|
| `candidate_id` | ổn định, tái lập: `sha1(anh_sha256 · nguon · nguon_sha · box làm tròn 1 px)[:16]` — chạy lại cùng cấu hình ra cùng id |
| `anh_sha256` · `video` · `khung` | ảnh gốc (manifest V3 / DS) |
| `split_role` · `prior_exposure` | **kế thừa** từ manifest V3.1 (QĐ 327 / 328) — đọc qua [DATASET_TABLE](../../data/DATASET_TABLE.xlsx) ← `configs/data_sources.yaml` (AIMS §13.2 D6, QĐ 336); không ghi tay |
| `nguon` | `rf` · `pixel` · `gpt_discovery` · `nguoi` (người vẽ thêm) |
| `nguon_sha` | sha cấu hình nguồn: RF = `weights_sha256` + cấu hình; pixel = phiên bản code + tham số; GPT = `model_id` + `prompt_version` + sha prompt (+ D0 / D1 / D2) — **vấn đề 3 §6d** |
| `loai_box` | 1 trong 5 loại (§3.2) |
| `box` | `[x0, y0, x1, y1]` px ảnh gốc (OBB: thêm `goc`) |
| `diem` · `hang` | điểm nguồn (RF score / độ lệch pixel / độ tin GPT) · thứ hạng trong ảnh theo nguồn |
| `cum_id` · `dai_dien` | cụm gộp trùng (§3.3) · có phải bản đại diện cụm |
| `hien_thi` · `ly_do_an` | `hien` / `an` (vẫn lưu) · lý do (§3.4) |
| `cha` | id ứng viên gốc nếu là bản dẫn xuất (vd `tight_box` từ `rf_proposal_box`) |
| `tao_luc` · `lo_id` · `cau_hinh_store_sha` | thời điểm · lô Stage 1 · sha cấu hình Store |

### 3.2 Năm loại box (QĐ 313, tên giữ đúng SRS-KT-003)
`rf_proposal_box` (đề xuất của bộ dò) · `pixel_candidate_region` (vùng lệch nền) · `tight_box` (box sát vết, dẫn xuất) · `review_roi` (ô cho người xem, có thể gộp nhiều ứng viên) · `training_box` (box đã người xác nhận, chỉ FID-027 sinh). Store nhận 4 loại đầu; `training_box` Store chỉ lưu tham chiếu, không tự tạo.
**Câu mở Q1:** box của **GPT Discovery** thuộc loại nào? Claude đề xuất: dùng `rf_proposal_box` cho mọi box "đề xuất" và phân biệt bằng `nguon` (rf / gpt_discovery) — hoặc đổi tên thành `proposal_box` (phải sửa SRS-KT-003). Andy quyết.

### 3.3 Gộp trùng — ghi, không bỏ
Trong một ảnh: các ứng viên IoU ≥ `iou_gop` (mặc định 0,5 — như nháp B `iom`) cùng một cụm `cum_id`; đại diện = điểm cao nhất của nguồn ưu tiên (`thu_tu_nguon` trong cấu hình); các bản còn lại `hien_thi = an`, `ly_do_an = trung_cum`. **Nhiều nguồn cùng cụm = bằng chứng nhiều nguồn** (đếm theo nguồn, không theo box) — FID-026 đọc số này.

### 3.4 Trạng thái hiển thị — không xoá (QĐ 311 / 316)
`ly_do_an` ∈ `ngoai_top_k` (nháp B: ngoài 7 box/ảnh → "xem thêm") · `trung_cum` · `ngoai_dai_cap` · `diem_thap` · `nguoi_an` (người bấm ẩn trên trang). **Không có thao tác xoá**; đổi trạng thái ghi `lich_su` (ai / khi / từ → sang). Phần D V2 "loại box" → **"ẩn, vẫn lưu"** (đang chờ Andy — TASK §6b bước 0) khớp đúng trạng thái này.

### 3.5 Lineage + chặn Gold (QĐ 327 mục 8)
- Mỗi bản ghi mang `split_role` của ảnh gốc; bản dẫn xuất (`cha`) mang `split_role` của gốc.
- `xuat(muc_dich)`: `muc_dich ∈ {train, tune, prompt, rag}` → **từ chối** mọi bản ghi `split_role ∈ {GOLD_V1_LIMITED, GOLD, EFFORT}` (lỗi, không lọc im lặng); `muc_dich = cham` mới đọc được Gold.
- Ảnh không có trong manifest → `split_role = UNKNOWN` → cũng bị từ chối khi xuất train.

### 3.6 Lưu trữ + giao diện (cho T28b / FID-024 / FID-022)
- Lưu: `runs/STORE/<lo_id>/candidates.jsonl` (1 dòng / ứng viên) + `store_manifest.json` (sha cấu hình, sha tệp, số bản ghi theo nguồn / loại / trạng thái). Đổi bản ghi = thêm dòng `lich_su`, không ghi đè.
- Giao diện: `them(ban_ghi)` · `gop(anh)` · `doc(anh, hien_thi=None, nguon=None)` · `cho_cong(anh, top_k)` (danh sách gửi cổng VLM, phần còn lại có `ly_do_an`) · `doi_hien_thi(id, moi, ly_do, ai)` · `xuat(muc_dich)`.
- **Bộ chuyển nháp B:** đọc đầu ra hiện hành `stage1_lo` (`lay_nhap_iou` = 7 box hiện · `ngoai_top_k_iou` = "xem thêm") → bản ghi `nguon = rf`, `loai_box = rf_proposal_box`, top-7 `hien`, còn lại `an / ngoai_top_k`. Nháp B vận hành **không đổi kết quả** (test so số box hiện trước / sau).

## 4. Kiểm (dự kiến, khi code)
T1 `candidate_id` tái lập (chạy 2 lần cùng id) · T2 không bản ghi nào mất: số vào = số trong Store ở mọi bước gộp / ẩn · T3 gộp trùng IoU ≥ 0,5 cùng cụm, đếm nguồn đúng · T4 không có hàm xoá; đổi trạng thái có `lich_su` · T5 `xuat("train")` gặp Gold / EFFORT / UNKNOWN → lỗi · T6 bản dẫn xuất kế thừa `split_role` · T7 bộ chuyển nháp B: số box hiện = nháp B hiện hành trên lô L01 · T8 `nguon_sha` đủ cho rf / pixel / gpt_discovery.

## 5. Kết luận
(DRAFT — **HOÃN theo QĐ 333** (Andy Tin #1732): chỉ duyệt / code khi EXP-134 / EXP-133 chứng minh GPT có giá trị. Trong lúc chờ: EXP-133 ghi box Discovery ra JSON **dùng đúng tên trường §3.1** (`candidate_id` · `anh_sha256` · `nguon` · `nguon_sha` · `box` · `diem`) để Store nhập sau, không làm lại. Q1 để mở.)

## Lịch sử
| Version | Ngày | Thay đổi |
|---|---|---|
| v0.1 | 2026-11-15 | Tạo (T03, Andy Tin #1729 "ok" viết FID-023; QĐ 332 — nền cho T28b) |
