import csv, collections, sys, json
from pathlib import Path
import numpy as np, cv2
R = Path(r"D:\AutoLine\experiments\ALN-EXP-013_20261030_VUNG_CAP_GAN_TRUNG_THUOC_LO\results")
RAW = Path(r"D:\AutoLine\data\raw\cableinspect_ad")
rows = list(csv.DictReader(open(R / "bang_vung_cap.csv", encoding="utf8")))
bad = [r for r in rows if r["ROI_UNRELIABLE"] == "True"]
print(len(bad), collections.Counter(r["image_id"].split("/")[-1][:7] for r in bad))
print("rong", sorted(round(float(r["rong"])) for r in bad if r["rong"])[:50], sorted(round(float(r["rong"])) for r in bad if r["rong"])[-12:], "loi", sum(1 for r in bad if not r["rong"]))
step = max(1, len(bad) // 12)
tt = []
for r in bad[::step][:12]:
    im = cv2.imdecode(np.fromfile(str(RAW / r["image_id"]), np.uint8), 1)
    if r["rong"]:
        m, c, m2, c2 = [float(r[k]) for k in ("mu", "cu", "md", "cd")]
        cv2.line(im, (0, int(c)), (1920, int(m * 1920 + c)), (0, 0, 255), 3)
        cv2.line(im, (0, int(c2)), (1920, int(m2 * 1920 + c2)), (0, 0, 255), 3)
    cv2.putText(im, r["rong"], (20, 60), cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 255, 255), 4)
    tt.append(cv2.resize(im[:900], (640, 300)))
cv2.imwrite(sys.argv[1], np.vstack([np.hstack(tt[i:i + 3]) for i in range(0, len(tt) - len(tt) % 3, 3)]))
