import sys
from pathlib import Path

from converter.heic import convert_heic_to_jpeg


def add_subparser(subparsers):
    parser = subparsers.add_parser("heic2jpg", help="Convert HEIC files to JPEG")
    parser.add_argument("input", type=Path, help="Input HEIC file or directory")
    parser.add_argument("-o", "--output", type=Path, help="Output file or directory")
    parser.add_argument("-q", "--quality", type=int, default=95, help="JPEG quality 1-100 (default: 95)")
    parser.add_argument("-r", "--recursive", action="store_true", help="Recurse into subdirectories")
    parser.set_defaults(func=run)


def _collect_heic_files(path: Path, recursive: bool) -> list[Path]:
    if path.is_file():
        return [path]
    pattern = "**/*" if recursive else "*"
    return sorted(p for p in path.glob(pattern) if p.suffix.lower() == ".heic")


def _resolve_output(input_path: Path, output_arg: Path | None, input_arg: Path) -> Path:
    if output_arg:
        if output_arg.suffix:
            return output_arg
        output_dir = output_arg / input_path.relative_to(input_arg)
        return output_dir.with_suffix(".jpg")
    return input_path.with_suffix(".jpg")


def run(args):
    input_path = args.input.resolve()

    if not input_path.exists():
        print(f"Error: {args.input} does not exist", file=sys.stderr)
        sys.exit(1)

    files = _collect_heic_files(input_path, args.recursive)
    if not files:
        print(f"No HEIC files found in {args.input}", file=sys.stderr)
        sys.exit(1)

    errors = 0
    for f in files:
        output = _resolve_output(f, args.output, input_path)
        output.parent.mkdir(parents=True, exist_ok=True)
        try:
            print(f"Converting {f.name} → {output.name}")
            convert_heic_to_jpeg(f, output, args.quality)
        except Exception as e:
            print(f"Error converting {f.name}: {e}", file=sys.stderr)
            errors += 1

    converted = len(files) - errors
    print(f"Converted {converted} file{'s' if converted != 1 else ''}")
    if errors:
        print(f"{errors} file{'s' if errors != 1 else ''} failed", file=sys.stderr)
        sys.exit(1)
