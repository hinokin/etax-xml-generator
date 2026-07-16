"""Validation-layer tests.

The official NTA schemas are not committed (see ``schemas/README.md``). When they
are not present locally — as on CI — the XSD-validation tests skip with a clear
reason, so the quality gate stays meaningful without redistributing government
schemas. When the schemas are provided, these tests validate generated XML
against the real official XSD.
"""

from __future__ import annotations

from pathlib import Path

import pytest
from lxml import etree

from etax_xml_generator.validation import (
    ValidationIssue,
    load_schema,
    resolve_schema,
    validate,
)
from etax_xml_generator.validation.validator import SchemaNotAvailableError

FIXTURES = Path(__file__).parent / "fixtures"
MINIMAL_VALID = FIXTURES / "minimal_valid.xml"

try:
    _SCHEMA_PATH: Path | None = resolve_schema("RSH0050")
except SchemaNotAvailableError:
    _SCHEMA_PATH = None

requires_schemas = pytest.mark.skipif(
    _SCHEMA_PATH is None,
    reason="Official NTA schemas not present locally (see schemas/README.md); "
    "XSD-validation tests run only when the schemas are provided.",
)


def test_resolve_schema_rejects_unknown_form() -> None:
    with pytest.raises(KeyError):
        resolve_schema("NOPE9999")


@requires_schemas
def test_schema_loads() -> None:
    schema = load_schema(resolve_schema("RSH0050"))
    assert "DATA" in schema.elements


@requires_schemas
def test_minimal_instance_is_valid_against_official_xsd() -> None:
    schema = load_schema(resolve_schema("RSH0050"))
    issues = validate(MINIMAL_VALID.read_bytes(), schema)
    assert issues == [], "\n".join(str(i) for i in issues)


@requires_schemas
def test_missing_required_element_is_reported() -> None:
    schema = load_schema(resolve_schema("RSH0050"))
    tree = etree.parse(str(MINIMAL_VALID))
    ns = {"sh": "http://xml.e-tax.nta.go.jp/XSD/shohi"}
    tetsuzuki = tree.find(".//sh:TETSUZUKI", ns)
    assert tetsuzuki is not None
    parent = tetsuzuki.getparent()
    assert parent is not None
    parent.remove(tetsuzuki)

    issues = validate(etree.tostring(tree), schema)
    assert issues, "removing a required element should produce validation issues"
    assert all(isinstance(i, ValidationIssue) for i in issues)
    joined = "\n".join(f"{i.path} {i.reason}" for i in issues)
    assert "TETSUZUKI" in joined
