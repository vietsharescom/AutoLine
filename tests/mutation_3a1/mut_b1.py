"""T3 buoc 1: pha tung luat, canary tuong ung phai do (AssertionError / sai ket qua), khong phai loi dung test."""
import sys
sys.path[:0] = [sys.argv[1] + "/src", sys.argv[1] + "/tests"]
import numpy as np  # noqa: E402
from autoline import geometry as G, masks as M  # noqa: E402
import test_geometry as TG  # noqa: E402
import test_masks as TM  # noqa: E402


def phai_do(ten, test, patch, restore):
    patch()
    try:
        test()
        print("XANH (CHUA DAT)", ten)
    except AssertionError:
        print("do dung", ten)
    except Exception as e:  # noqa: BLE001
        print("do LOI KHAC", ten, type(e).__name__, e)
    finally:
        restore()


o_aabb, o_iou, o_dice, o_cld, o_ver = G.mask_aabb, M.mask_iou, M.dice, M.cldice, G.GEOMETRY_VERSION
# G2: quy uoc tam pixel
phai_do("G2 tam pixel", TG.test_t005_G2_mot_pixel_la_1x1_bien_pixel,
        lambda: setattr(G, "mask_aabb", lambda m: [b + 0.5 if i < 2 else b - 1 for i, b in enumerate(o_aabb(m))] if o_aabb(m) else None),
        lambda: setattr(G, "mask_aabb", o_aabb))
# M3: rong-rong tra 0 nhu LVL
phai_do("M3 iou rong-rong = 0", TM.test_t005_M3_rong_rong_undefined,
        lambda: setattr(M, "mask_iou", lambda a, b: 0.0 if not (np.any(a) or np.any(b)) else o_iou(a, b)),
        lambda: setattr(M, "mask_iou", o_iou))
phai_do("M3 cldice rong-rong = 0", TM.test_t005_M3_rong_rong_undefined,
        lambda: setattr(M, "cldice", lambda a, b: 0.0),
        lambda: setattr(M, "cldice", o_cld))
# version cu
phai_do("version LVL", TG.test_t005_version,
        lambda: setattr(G, "GEOMETRY_VERSION", "lvl.geometry 1.0"), lambda: setattr(G, "GEOMETRY_VERSION", o_ver))
# M1: bo kiem polygon
o_dec = M.decode
phai_do("M1 bo kiem dinh", lambda: TM.test_t005_M1_polygon_duoi_3_dinh([[0, 0, 1, 1]]),
        lambda: setattr(M, "decode", lambda s, h, w: np.zeros((h, w), np.uint8)), lambda: setattr(M, "decode", o_dec))
