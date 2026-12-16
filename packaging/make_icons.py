"""Draw the app icon and write icon.png, icon.ico (Windows) and, on macOS, icon.icns."""
import shutil
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
OUT = HERE / "build"


def draw(size: int = 1024) -> Image.Image:
    im = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    m = size // 12
    d.rounded_rectangle((m, m, size - m, size - m), radius=size // 5,
                        fill=(25, 25, 27, 255), outline=(46, 46, 52, 255), width=max(2, size // 64))
    fw, fh = size * 0.38, size * 0.58
    x0, y0 = (size - fw) / 2, (size - fh) / 2
    d.rounded_rectangle((x0, y0, x0 + fw, y0 + fh), radius=size // 24,
                        outline=(237, 237, 237, 255), width=max(3, size // 28))
    cx, cy, r = size * 0.51, size * 0.50, size * 0.105
    d.polygon([(cx - r * 0.78, cy - r), (cx - r * 0.78, cy + r), (cx + r, cy)], fill=(124, 92, 255, 255))
    d.line([(x0 - size * 0.08, y0 + fh * 0.68), (x0 + fw + size * 0.08, y0 + fh * 0.34)],
           fill=(124, 92, 255, 255), width=max(3, size // 32))
    return im


def main() -> None:
    OUT.mkdir(exist_ok=True)
    im = draw()
    im.save(OUT / "icon.png")
    im.save(OUT / "icon.ico", sizes=[(s, s) for s in (16, 24, 32, 48, 64, 128, 256)])
    root = HERE.parent
    site_static = root / "src" / "clipcutter" / "site" / "static"
    web_img = root / "web" / "img"
    for target, sz in [
        (site_static / "icon-192.png", 192),
        (site_static / "icon-512.png", 512),
        (web_img / "icon.png", 192),
        (web_img / "favicon.png", 64),
        (web_img / "apple-touch-icon.png", 180),
    ]:
        if target.parent.is_dir():
            im.resize((sz, sz), Image.LANCZOS).save(target)
    if sys.platform == "darwin":
        iconset = OUT / "icon.iconset"
        shutil.rmtree(iconset, ignore_errors=True)
        iconset.mkdir()
        for s in (16, 32, 128, 256, 512):
            im.resize((s, s), Image.LANCZOS).save(iconset / f"icon_{s}x{s}.png")
            im.resize((s * 2, s * 2), Image.LANCZOS).save(iconset / f"icon_{s}x{s}@2x.png")
        subprocess.run(["iconutil", "-c", "icns", str(iconset), "-o", str(OUT / "icon.icns")], check=True)
    print("icons in", OUT)


if __name__ == "__main__":
    main()
