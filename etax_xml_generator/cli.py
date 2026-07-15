"""Command-line demonstration interface.

Usage (fully wired in a later milestone)::

    python -m etax_xml_generator <input.json> -o <output.xtx>

For now this provides the argument surface and a clear message, so the package is
runnable from the first commit without pretending to do work it does not yet do.
"""

from __future__ import annotations

import argparse
import sys
from collections.abc import Sequence


def build_parser() -> argparse.ArgumentParser:
    """Return the CLI argument parser."""
    parser = argparse.ArgumentParser(
        prog="etax_xml_generator",
        description="Generate NTA e-Tax (.xtx) XML from tax data and validate it "
        "against the official XSD schema set.",
    )
    parser.add_argument("input", help="Path to the input JSON file.")
    parser.add_argument(
        "-o",
        "--output",
        default="out/return.xtx",
        help="Path to write the generated .xtx file (default: %(default)s).",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Entry point. Returns a process exit code."""
    parser = build_parser()
    args = parser.parse_args(argv)
    # The generation pipeline is implemented in subsequent milestones.
    print(
        f"e-Tax XML Generator {_version()} — input={args.input!r} "
        f"output={args.output!r}. Generation pipeline not yet wired in this build.",
        file=sys.stderr,
    )
    return 0


def _version() -> str:
    from etax_xml_generator import __version__

    return __version__


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
