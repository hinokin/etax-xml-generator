"""Validate generated e-Tax XML against the official NTA XSD schema set.

Two facts about the official schemas drive this module:

1. The NTA schemas are not strictly XSD-1.0 conformant (a derived group in the
   common vocabulary is an illegal restriction). A strict loader raises during
   *schema* build, so schemas are loaded with ``xmlschema``'s lax build mode.
   Instance validation itself remains strict — only the schema *build* is lax.

2. The ``.xtx`` document root is ``DATA``. Individual form files define reusable
   groups, so validation targets the root (``R*``) schema that declares the
   global ``DATA`` element (e.g. ``shohi/RSH0050-002.xsd``).

The official schemas are not redistributed with this repository (see
``schemas/README.md``); :data:`SCHEMA_ROOT` points at the local, git-ignored
``schemas/`` directory that the developer populates.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import xmlschema

#: Root directory holding the locally-provided official NTA schemas.
SCHEMA_ROOT: Path = Path(__file__).resolve().parents[2] / "schemas"

#: Map of supported form codes to their root schema, relative to SCHEMA_ROOT.
_FORM_SCHEMAS: dict[str, Path] = {
    # 消費税及び地方消費税中間申告(個人)
    "RSH0050": Path("shohi") / "RSH0050-002.xsd",
}


class SchemaNotAvailableError(FileNotFoundError):
    """Raised when a required official schema file is not present locally."""


@dataclass(frozen=True)
class ValidationIssue:
    """A single schema-validation problem, with enough context to debug quickly."""

    path: str | None
    reason: str
    constraint: str | None = None

    def __str__(self) -> str:
        where = self.path or "(document root)"
        detail = f" [{self.constraint}]" if self.constraint else ""
        return f"{where}: {self.reason}{detail}"


def resolve_schema(form_code: str, schema_root: Path | None = None) -> Path:
    """Return the path to the root schema for ``form_code``.

    Raises:
        KeyError: if the form code is not supported.
        SchemaNotAvailableError: if the schema file is not present locally.
    """
    root = schema_root or SCHEMA_ROOT
    try:
        relative = _FORM_SCHEMAS[form_code]
    except KeyError as exc:
        supported = ", ".join(sorted(_FORM_SCHEMAS)) or "(none)"
        raise KeyError(f"Unsupported form code {form_code!r}. Supported: {supported}.") from exc
    path = root / relative
    if not path.exists():
        raise SchemaNotAvailableError(
            f"Schema for {form_code!r} not found at {path}. "
            "Provide the official NTA schemas locally (see schemas/README.md)."
        )
    return path


def load_schema(schema_path: str | Path) -> xmlschema.XMLSchema:
    """Load an official NTA root schema in lax build mode.

    Lax build tolerates the NTA schemas' non-conformant constructs while still
    producing a schema object capable of strict instance validation.
    """
    return xmlschema.XMLSchema(str(schema_path), validation="lax")


def validate(xml: str | bytes, schema: xmlschema.XMLSchema) -> list[ValidationIssue]:
    """Validate an XML document against ``schema``.

    Returns an empty list when the document is schema-valid; otherwise a list of
    :class:`ValidationIssue`, one per problem found.
    """
    issues: list[ValidationIssue] = []
    for error in schema.iter_errors(xml):
        path = getattr(error, "path", None)
        reason = getattr(error, "reason", None) or str(error)
        validator = getattr(error, "validator", None)
        constraint = getattr(validator, "local_name", None) if validator is not None else None
        issues.append(
            ValidationIssue(
                path=str(path) if path is not None else None,
                reason=str(reason),
                constraint=str(constraint) if constraint is not None else None,
            )
        )
    return issues
