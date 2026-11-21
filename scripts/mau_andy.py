"""Ảnh trong các thư mục MẪU Andy chỉ (phiên 68) — danh sách chuẩn configs/mau_andy_v0.yaml; ảnh là bản sao y hệt
data/raw/linevue/good/ (Andy chuyển thư mục mẫu vào good/<nhóm> · anomaly/<nhóm>, Tin #2687). Dùng chung cho mọi script khảo sát mẫu."""
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
KHO = ROOT / "data" / "raw" / "linevue"


def ten(nhom: str) -> set[str]:
    """Danh sách CHUẨN = configs/mau_andy_v0.yaml (số đo phiên 68 dựa trên đó). Ảnh mới Andy thêm vào thư mục mẫu → moi()."""
    return set(yaml.safe_load((ROOT / "configs" / "mau_andy_v0.yaml").read_text(encoding="utf-8"))["nhom"][nhom]["anh"])


def moi(nhom: str) -> set[str]:
    """Ảnh đang có trong thư mục mẫu (data/raw/linevue/<nhom> · good/<nhom> · anomaly/<nhom>) nhưng CHƯA có trong danh sách chuẩn."""
    co = set()
    for d in (KHO / nhom, KHO / "good" / nhom, KHO / "anomaly" / nhom):
        if d.exists():
            co |= {p.name for p in d.glob("*.jpg")}
    return co - ten(nhom)


def duong(nhom: str) -> list[Path]:
    """Đường ảnh trong kho gốc good/ (bản sao y hệt thư mục mẫu)."""
    return [KHO / "good" / t for t in sorted(ten(nhom))]
