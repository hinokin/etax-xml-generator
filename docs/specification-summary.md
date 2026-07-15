# e-Tax XML Generator Specification Summary

> Source:
> National Tax Agency (NTA) e-Tax XML Specification
>
> This document is a summarized implementation note for this repository.
> It is NOT an official specification.
> Refer to the official NTA documentation for authoritative details.

---

# Project Goal

Implement a Python module that generates valid e-Tax XML (.xtx) files compliant with the National Tax Agency specifications.

The module should:

- Map application data into the required XML structure
- Generate XML files
- Validate XML against official XSD files
- Produce output accepted by e-Tax

---

# Overall Architecture

Input

↓

Internal Data Model

↓

Mapper

↓

XML Builder

↓

XSD Validator

↓

Output (.xtx)

---

# Official XSD Structure

The official schema consists of multiple domains.

Examples include:

- general/
- hojin/
- shotoku/
- shohi/
- saiken/
- kansetsu/
- hoteishiryo/
- shisan/
- tokueichosa/
- etc.

The implementation should support modular schema loading.

---

# Common Namespace

Example

http://xml.e-tax.nta.go.jp/XSD/general

General.xsd defines common reusable types including:

- FormAttribute
- name
- n-kana
- office codes
- tax item definitions
- common references

---

# XML Generation Requirements

The generator should

- create valid XML
- preserve element order
- preserve namespaces
- preserve required attributes
- generate UTF-8 XML

---

# Validation Requirements

Every generated XML should be validated against the official XSD.

Suggested libraries

- lxml
- xmlschema

Validation errors should include

- filename
- xpath
- line number (if available)
- XSD message

---

# Data Mapping

The generator should separate

Business Data

↓

Mapping Layer

↓

XML Layer

Avoid mixing XML construction with business logic.

---

# Python Design

Suggested layers

domain/

mapping/

builder/

validator/

schemas/

cli/

tests/

---

# Error Handling

Handle

- missing required fields
- invalid enum
- invalid date
- invalid namespace
- XSD validation errors

Errors should be descriptive.

---

# Testing

Tests should include

- XML generation
- XSD validation
- snapshot tests
- regression tests

---

# Repository Goal

This repository demonstrates a production-quality implementation approach for generating e-Tax XML using Python.

It serves both as

- an MVP implementation
- an engineering portfolio
- a technical proof of execution

---

# Notes

This repository references the official NTA specifications.

Official specification documents and XSD files are not redistributed here unless licensing permits.

Refer to the National Tax Agency documentation for authoritative specifications.