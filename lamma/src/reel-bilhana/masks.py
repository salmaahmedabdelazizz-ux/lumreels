"""Per-stage visibility masks for the printed word: white where the plate surface is clean."""
import sys, os, cv2, numpy as np
src, out = sys.argv[1], sys.argv[2]
ref = cv2.imread(os.path.join(src, "0-empty.png")).astype(np.float32)
for name in ["1-full", "2-half", "3-finished"]:
    im = cv2.imread(os.path.join(src, name + ".png")).astype(np.float32)
    diff = np.abs(im - ref).max(axis=2)
    occ = np.clip((diff - 14) / 30, 0, 1)
    occ = cv2.dilate(occ, np.ones((9, 9), np.uint8))
    occ = cv2.GaussianBlur(occ, (0, 0), 3)
    vis = (1 - occ) * 255
    cv2.imwrite(os.path.join(out, f"mask-{name}.png"), vis.astype(np.uint8))
    print(name, "visible %.0f%%" % (vis.mean() / 2.55))
