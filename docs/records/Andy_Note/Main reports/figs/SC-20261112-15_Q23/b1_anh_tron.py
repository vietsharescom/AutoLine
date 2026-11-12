"""Tin #1011 bước 1 — lấy ảnh F100 (Q4, vùng dày đặc, bộ khó vẽ EXP-065) TRƠN, không box, để Claude tự vẽ trước khi xem đáp án / GPT / RF.
Chỉ in mã ảnh + cỡ ảnh; KHÔNG in đáp án."""
import importlib.util, sys
from pathlib import Path
from PIL import Image
ROOT = Path(r"D:\AutoLine"); HERE = Path(__file__).parent
sys.path.insert(0, str(ROOT / "src"))
def _nap(p, ten):
    sp = importlib.util.spec_from_file_location(ten, p); m = importlib.util.module_from_spec(sp)
    sys.path.insert(0, str(Path(p).parent)); sp.loader.exec_module(m); return m
X82 = _nap(next((ROOT / "experiments").glob("ALN-EXP-082_*/gop_moi.py")), "x082")
G6 = X82._mod("ALN-EXP-046_*/g.py", "g046")
anh = G6.nap_tap("q4")[0]
KEY = "f00016244_000187"
a = [x for x in anh if KEY in x["path"]]
print("ma:", [x["ma"] for x in a])
im = Image.open(ROOT / "data/raw/linevue" / a[0]["path"]).convert("RGB")
print("co:", im.size)
im.resize((im.width // 2, im.height // 2)).save(HERE / "f100_tron_nho.png")
im.crop((700, 0, 1300, im.height)).save(HERE / "f100_tron_cat.png")
