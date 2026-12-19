"""Makes textures/caoba.jpg: a seamless mahogany grain (512 px) for the web model.
Blender's procedural grain doesn't export to glTF, so the model uses this image instead.
Run: python design/3d/comedor-hero/make_wood_texture.py  (needs numpy and Pillow)"""
import os
import numpy as np
from PIL import Image

N = 512
rng = np.random.default_rng(1985)
y, x = np.mgrid[0:N, 0:N] / N  # 0..1, and every term below is periodic over 1, so the image tiles

# Slow wobble of the grain lines along their length
warp = sum(rng.uniform(0.001, 0.003) * np.sin(2 * np.pi * (k * x + rng.uniform())) for k in (1, 2, 3, 5))
# Grain: many thin bands across y, of varying strength
g = sum(rng.uniform(0.2, 1) / k ** 0.6 * np.sin(2 * np.pi * (k * (y + warp) + rng.uniform())) for k in range(6, 60, 3))
g = (g - g.min()) / (g.max() - g.min())
# Fine streaks along the grain
fine = sum(np.sin(2 * np.pi * (k * (y + warp * 2) + rng.uniform())) for k in range(90, 160, 11))
fine = (fine - fine.min()) / (fine.max() - fine.min())
# Broad, soft light and dark patches so the surface doesn't look striped
patch = sum(np.sin(2 * np.pi * (a * x + b * y + rng.uniform())) for a, b in ((1, 1), (2, -1), (1, 3)))
patch = (patch - patch.min()) / (patch.max() - patch.min())
v = np.clip(0.45 * g + 0.2 * fine + 0.35 * patch, 0, 1)

dark = np.array([58, 22, 16])   # sRGB, read from the photo's shadows
light = np.array([112, 46, 34])  # sRGB, read from the photo's lit tabletop
img = (dark + (light - dark) * v[..., None]).astype(np.uint8)
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'textures', 'caoba.jpg')
Image.fromarray(img).save(out, quality=86)
print('saved', out)
