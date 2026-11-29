"""Retalla el fons blanc dels avatars (flood fill des de les vores) -> PNG transparents."""
import sys, glob, os
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

src, dst = sys.argv[1], sys.argv[2]
os.makedirs(dst, exist_ok=True)
for f in sorted(glob.glob(os.path.join(src, "*.jpeg"))):
    im = Image.open(f).convert("RGB")
    a = np.asarray(im).astype(int)
    light = (a.min(axis=2) > 225) & ((a.max(axis=2) - a.min(axis=2)) < 30)
    lab, _ = ndimage.label(light)
    border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    bg = np.isin(lab, list(border))
    bg = ndimage.binary_opening(bg, iterations=1)
    alpha = Image.fromarray(((~bg) * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(1.2))
    rgba = im.convert("RGBA"); rgba.putalpha(alpha)
    rgba = rgba.crop(rgba.getbbox())
    name = os.path.basename(f).replace(".jpeg", ".png")
    rgba.save(os.path.join(dst, name))
    print(name, rgba.size)
