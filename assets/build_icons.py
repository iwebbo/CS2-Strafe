"""Régénère les icônes depuis assets/cs2strafe.svg (source unique).

Prérequis : Google Chrome / Chromium (rendu SVG) et Pillow.
    python3 assets/build_icons.py
Produit : cs2strafe-256.png (icône de fenêtre), cs2strafe.ico (exe Windows, 16→256 px).
"""
import pathlib, shutil, subprocess, tempfile
from PIL import Image

here = pathlib.Path(__file__).resolve().parent
svg = here / "cs2strafe.svg"
chrome = next(c for c in ("google-chrome", "chromium", "chromium-browser", "chrome") if shutil.which(c))
with tempfile.TemporaryDirectory() as tmp:
    html = pathlib.Path(tmp) / "i.html"
    html.write_text(
        "<html><body style='margin:0;background:transparent'>"
        f"<img src='{svg.as_uri()}' width=1024 height=1024></body></html>"
    )
    big = pathlib.Path(tmp) / "big.png"
    subprocess.run([chrome, "--headless", "--disable-gpu", "--hide-scrollbars",
                    "--default-background-color=00000000", "--window-size=1024,1024",
                    f"--screenshot={big}", html.as_uri()], check=True, capture_output=True)
    img = Image.open(big).convert("RGBA")
img.resize((256, 256), Image.LANCZOS).save(here / "cs2strafe-256.png", optimize=True)
img.save(here / "cs2strafe.ico", sizes=[(s, s) for s in (16, 20, 24, 32, 40, 48, 64, 128, 256)])
print("ok :", here / "cs2strafe-256.png", here / "cs2strafe.ico")
