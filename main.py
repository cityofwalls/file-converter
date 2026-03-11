import argparse
import sys

from commands import heic2jpg


def main():
    parser = argparse.ArgumentParser(description="File format converter")
    subparsers = parser.add_subparsers(dest="command")
    heic2jpg.add_subparser(subparsers)

    args = parser.parse_args()
    if not args.command:
        parser.print_help()
        sys.exit(1)

    args.func(args)


if __name__ == "__main__":
    main()
