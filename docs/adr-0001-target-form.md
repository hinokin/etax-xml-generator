# ADR-0001: Target form for the validated vertical slice

**Status:** Accepted
**Date:** 2026-07

## Context

The official NTA e-Tax schema set contains 34,000+ interlinked XSD files across
19 tax domains. A production module cannot implement all of them at once; the
first milestone needs a single form that can be generated and **validated against
the real official XSD end to end**, chosen to maximise confidence while keeping
the schema graph tractable.

## Decision

The first validated vertical slice targets **`RSH0050` — 消費税及び地方消費税中間申告(個人)**
(root schema `shohi/RSH0050-002.xsd`).

Rationale:

- It is a **real official form**, not a toy schema.
- Its root schema pulls in only ~5 imports/includes, so vendoring the transitive
  dependency set is small and the schema builds quickly.
- Almost all form-body fields are optional, so a **minimal instance can be made
  schema-valid** — giving an unambiguous green signal early.
- The same generation pattern extends additively to heavier priority forms
  (所得税 / 消費税 申告書) without changing the architecture.

## Key schema findings (validated in code)

Discovered while making a minimal instance validate against the official XSD:

- **Lax schema build is required.** `xmlschema.XMLSchema(path)` (strict) fails on
  the NTA schemas (`illegal restriction` on a derived group in the common
  vocabulary). Loading with `validation="lax"` builds the schema; instance
  validation stays strict.
- **The document root is `DATA`**, an envelope containing `RSH0050 → {CATALOG,
  CONTENTS → {IT, SHD010}}`. Individual form files define groups, so validation
  targets the root schema that declares the global `DATA` element.
- **Namespace of a child follows where its type is defined**, not its parent:
  `ZEIMUSHO/zeimusho_CD` is in the *general* namespace (its type lives in
  `General.xsd`), while `TETSUZUKI/procedure_CD` is in the *shohi* namespace
  (defined inline in the form).
- **`CATALOG` requires an element from the RDF namespace** (`xsd:any`,
  `processContents="lax"`).
- **The form body `SHD010` carries the common `FormAttribute` group** — `softNM`,
  `sakuseiNM`, `sakuseiDay` are required, plus a form `VR` version attribute.
- Schemas are `elementFormDefault="qualified"`: **element order and namespace
  prefixes are structurally required.**

## Consequences

- The validator is form-agnostic (`resolve_schema(form_code)` + `load_schema` +
  `validate`); adding a form is a registry entry plus mapper/builder/tests.
- Official schemas are provided locally and git-ignored; XSD-validation tests
  skip when absent (e.g. on CI) and run when present.
