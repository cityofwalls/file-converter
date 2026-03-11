# file-converter

CLI tool for converting file formats.

## Setup

```bash
uv sync
```

## Usage

### HEIC to JPEG

```bash
# Single file
uv run main.py heic2jpg photo.heic

# Custom output path
uv run main.py heic2jpg photo.heic -o photo.jpg

# Directory (batch)
uv run main.py heic2jpg ./photos/

# Recursive
uv run main.py heic2jpg ./photos/ -r

# Custom quality (default 95)
uv run main.py heic2jpg photo.heic -q 85
```
