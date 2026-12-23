"""Lock stop-motion stages onto the reference (empty plate) photo.
1) ECC affine alignment on the terrazzo background (plate masked out).
2) Composite only the plate disc from the aligned stage onto the reference background,
   so the background is pixel-identical across every cut.
usage: python3 align.py <dir with 0-empty.png and N-*.png>  -> writes aligned/<name>.png
"""
import sys, os, glob, cv2, numpy as np

d = sys.argv[1]
ref = cv2.imread(os.path.join(d, "0-empty.png"))
H, W = ref.shape[:2]
CX, CY, R = 804, 967, 566          # plate circle in the reference (Hough)
S = 0.25
os.makedirs(os.path.join(d, "aligned"), exist_ok=True)
cv2.imwrite(os.path.join(d, "aligned", "0-empty.png"), ref)

def gray(im):
    g = cv2.cvtColor(cv2.resize(im, None, fx=S, fy=S, interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY)
    return cv2.GaussianBlur(g, (5, 5), 0).astype(np.float32) / 255

g_ref = gray(ref)
bg_mask = np.full(g_ref.shape, 255, np.uint8)
cv2.circle(bg_mask, (int(CX * S), int(CY * S)), int((R + 60) * S), 0, -1)
g_ref = gray(ref)

disc = np.zeros((H, W), np.float32)
cv2.circle(disc, (CX, CY), R + 8, 1.0, -1)
disc = cv2.GaussianBlur(disc, (0, 0), 6)[..., None]

for f in sorted(glob.glob(os.path.join(d, "[1-9]-*.png"))):
    im = cv2.imread(f)
    if im.shape[:2] != (H, W):
        im = cv2.resize(im, (W, H), interpolation=cv2.INTER_LANCZOS4)
    warp = np.eye(2, 3, dtype=np.float32)
    crit = (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 300, 1e-6)
    _, warp = cv2.findTransformECC(g_ref, gray(im), warp, cv2.MOTION_AFFINE, crit, bg_mask, 5)
    warp_full = warp.copy(); warp_full[:, 2] /= S
    al = cv2.warpAffine(im, warp_full, (W, H), flags=cv2.INTER_LANCZOS4 | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REFLECT)
    out = (al.astype(np.float32) * disc + ref.astype(np.float32) * (1 - disc)).astype(np.uint8)
    name = os.path.basename(f)
    cv2.imwrite(os.path.join(d, "aligned", name), out)
    print(name, "shift=(%.1f, %.1f) scale=%.4f" % (warp_full[0, 2], warp_full[1, 2], np.sqrt(abs(np.linalg.det(warp[:, :2])))))
