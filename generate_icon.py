from pathlib import Path
import cairosvg
from PIL import Image
import io

BASE_DIR = Path(__file__).resolve().parent

SVG_FILE = BASE_DIR / "logo.svg"
PNG_FILE = BASE_DIR / "logo.png"
ICO_FILE = BASE_DIR / "app_icon.ico"

if not SVG_FILE.exists():
    raise FileNotFoundError("logo.svg not found")

png_data = cairosvg.svg2png(
    url=str(SVG_FILE),
    output_width=1024,
    output_height=1024
)

PNG_FILE.write_bytes(png_data)

image = Image.open(io.BytesIO(png_data)).convert("RGBA")

image.save(
    ICO_FILE,
    format="ICO",
    sizes=[
        (16, 16),
        (32, 32),
        (48, 48),
        (64, 64),
        (128, 128),
        (256, 256)
    ]
)

print("NEXORA icon generated successfully.")
print(f"PNG: {PNG_FILE}")
print(f"ICO: {ICO_FILE}")