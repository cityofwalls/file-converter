from pathlib import Path

import pillow_heif
from PIL import Image

pillow_heif.register_heif_opener()


def convert_heic_to_jpeg(input_path: Path, output_path: Path, quality: int = 95) -> Path:
    img = Image.open(input_path)
    img = img.convert("RGB")
    img.save(output_path, "JPEG", quality=quality)
    return output_path
