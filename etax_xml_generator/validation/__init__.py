"""Validation layer: validate generated XML against the official NTA XSD set.

The NTA schemas are not strictly XSD-1.0 conformant, so schemas are loaded with
``xmlschema``'s lax build mode. Instance validation itself remains strict.
"""

from __future__ import annotations

from etax_xml_generator.validation.validator import (
    SCHEMA_ROOT,
    SchemaNotAvailableError,
    ValidationIssue,
    load_schema,
    resolve_schema,
    validate,
)

__all__ = [
    "SCHEMA_ROOT",
    "SchemaNotAvailableError",
    "ValidationIssue",
    "load_schema",
    "resolve_schema",
    "validate",
]
