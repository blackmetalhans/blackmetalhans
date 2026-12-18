"""Optimiza y redimensiona banner.png y MANIFIESTO_*.jpg en ./assets/ para GitHub."""
import os, glob

try:
    from PIL import Image
except ImportError:
    print("Instala Pillow si quieres comprimir raster localmente: pip install pillow")
    raise SystemExit(0)

ASSETS = os.path.join(os.path.dirname(os.path.dirname(__file__)), "assets")
for path in sorted(glob.glob(os.path.join(ASSETS, "*.jpg")) + glob.glob(os.path.join(ASSETS, "banner.png"))):
    with Image.open(path) as im:
        max_w = 1600 if path.endswith("banner.png") else 1280
        if im.width > max_w:
            h = int(im.height * (max_w / im.width))
            im = im.resize((max_w, h), Image.Resampling.LANCZOS)
        if path.lower().endswith(".jpg"):
            im.convert("RGB").save(path, "JPEG", quality=84, optimize=True, progressive=True)
        else:
            im.save(path, "PNG", optimize=True)
        print("OK:", os.path.basename(path), os.path.getsize(path) // 1024, "KB")
