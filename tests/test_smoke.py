"""Smoke tests: the package imports and the CLI surface works.

These are intentionally minimal — a green harness for every later milestone.
"""

from __future__ import annotations

import etax_xml_generator
from etax_xml_generator.cli import build_parser, main


def test_package_imports_and_has_version() -> None:
    assert isinstance(etax_xml_generator.__version__, str)
    assert etax_xml_generator.__version__


def test_cli_parser_requires_input() -> None:
    parser = build_parser()
    args = parser.parse_args(["data.json", "-o", "out.xtx"])
    assert args.input == "data.json"
    assert args.output == "out.xtx"


def test_cli_main_runs() -> None:
    assert main(["data.json"]) == 0
