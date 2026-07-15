# e-Tax XML Generator

[![CI](https://github.com/hinokin/etax-xml-generator/actions/workflows/ci.yml/badge.svg)](https://github.com/hinokin/etax-xml-generator/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.11%2B-blue)
![Types](https://img.shields.io/badge/typing-mypy%20strict-blue)
![License](https://img.shields.io/badge/license-MIT-green)

**A Python module that maps calculated tax data to National Tax Agency (NTA) `.xtx` XML and validates the output against the official e-Tax XSD schema set.**

Built by a native Japanese software engineer to solve the part of this problem that is actually hard: correctly interpreting dense Japanese technical specifications and honoring the strict element-ordering and namespace discipline that the NTA schemas require.

> **Status:** 🚧 In active development. The project skeleton, tooling, and CI are in place (this milestone). The validated form pipeline is built up form-by-form in the milestones that follow — see [Roadmap](#roadmap).

---

## The real problem this solves

At first glance this looks like "write some XML with Python." It isn't. The NTA schema set is **34,000+ interlinked XSD files** across 19 tax domains (法人 / 所得 / 消費 / 共通 …). A *single* return form imports the shared vocabulary plus multiple namespaces and `include`s well over a dozen sub-schemas.

Three things make this work non-trivial, and none of them are Python:

1. **Interpreting the specification.** Every schema annotation is in Japanese (`共通ボキャブラリ`, `消費税及び地方消費税申告` …). The job is decoding *which* element goes *where*, with *which* code, in *what* order.
2. **Surface area & cross-references.** Forms are deeply nested graphs of imported/included schemas that must be followed precisely.
3. **Strict schema discipline.** The schemas are `elementFormDefault="qualified"`, so **element order and namespace prefixes are load-bearing**. One element out of order and e-Tax rejects the file.

This repository is built around getting those three right — and *proving* it with automated validation against the official XSDs.

---

## Architecture

Clean separation between business data and XML construction, so tax logic never leaks into the XML layer and vice versa.

```
  Application / calculated tax data
                │
                ▼
        Domain models          ← form data, independent of XML
                │
                ▼
        Mapping layer          ← business model → ordered XML structure
                │
                ▼
        XML builder (lxml)      ← element order, namespaces, required attrs
                │
                ▼
        XSD validator           ← validates against the OFFICIAL NTA schemas
                │
                ▼
        Generated .xtx XML  ✓ (schema-valid)
```

**Design principles:** single responsibility, separation of concerns, explicit data mapping, and test-driven development. Adding a new form is additive — existing forms are never modified.

---

## Quick start

```bash
# Install with dev tooling
make install            # or: pip install -e ".[dev]"

# Run the full quality gate (lint, format, types, tests) — the same as CI
make check

# Once the pipeline is wired and schemas are available locally:
make demo               # python -m etax_xml_generator examples/rsh0050_input.json -o out/return.xtx
```

---

## Project structure

```
etax-xml-generator/
├── etax_xml_generator/
│   ├── domain/        # form data models (no XML here)
│   ├── mapping/       # domain → ordered XML structure
│   ├── builder/       # XML construction (lxml)
│   ├── validation/    # XSD loading + validation with rich errors
│   ├── cli.py         # demo entry point
│   └── py.typed       # ships type information
├── schemas/           # official NTA XSDs — fetched locally, not redistributed
├── examples/          # input fixtures + expected output
├── tests/             # unit, mapping, snapshot, XSD-validation
├── docs/              # spec notes, architecture, ADRs
└── .github/workflows/ # CI: ruff + mypy + pytest on 3.11 & 3.12
```

---

## Engineering notes

A few non-obvious realities discovered while working through the official schemas — the kind of detail that only surfaces once you actually build against them:

- **The official NTA schemas are not strictly XSD-1.0 conformant.** A strict validator rejects them (`illegal restriction` on a derived group), so schemas are loaded in `xmlschema`'s lax build mode; instance validation itself stays strict.
- **The `.xtx` document root is `DATA`**, an envelope wrapping the form plus catalog and metadata. Individual form files define reusable *groups*, so validation targets the root (`R*`) schema that declares the global element.
- **`elementFormDefault="qualified"`** makes element order and namespace prefixes structurally required, not cosmetic.

---

## About the schemas & licensing

The official NTA XSDs are **not committed** to this repository — see [`schemas/README.md`](schemas/README.md). This keeps government-published specifications out of version control while still validating generated output against the real schemas locally. It also keeps the repository focused on the part that is genuinely mine: the mapping and generation code.

---

## Roadmap

The architecture is deliberately shaped so that **each additional form is additive**:

1. Define the domain model for the form.
2. Implement the mapper.
3. Register the form's schema.
4. Add generation + XSD-validation tests.

The first validated vertical slice targets a consumption-tax return; coverage then expands toward the priority forms (所得税 / 消費税), one validated slice at a time. Existing forms are never modified to add a new one.

---

## About the author

Native Japanese software engineer with a background in Python and data/XML work, comfortable reading and implementing dense Japanese technical documentation. This repository demonstrates how I approach NTA e-Tax XML generation: spec-faithful, validated against the official schemas, and built to be maintained as coverage grows.
