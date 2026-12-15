"""Builds favicon.ico and the maskable PWA icon from the identity suite's PNGs.
Usage: python platform_icons.py <output-dir>   (run build_suite.py + render_suite.mjs first)"""
import os, sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ID = os.path.dirname(HERE)
out = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
os.makedirs(out, exist_ok=True)

# favicon.ico with 16, 32 and 48 px images
imgs = [Image.open(os.path.join(ID, "logo", f"favicon-{n}.png")).convert("RGBA") for n in (16, 32, 48)]
imgs[2].save(os.path.join(out, "favicon.ico"), format="ICO", sizes=[(16, 16), (32, 32), (48, 48)], append_images=imgs[:2])

# maskable 512: the indigo master avatar keeps its S inside the central 70%, which sits inside the 80% safe zone
av = Image.open(os.path.join(ID, "social", "avatars", "avatar-indigo-1080.png")).convert("RGB").resize((512, 512), Image.LANCZOS)
av.save(os.path.join(out, "icon-maskable-512.png"), optimize=True)
print("favicon.ico, icon-maskable-512.png")
