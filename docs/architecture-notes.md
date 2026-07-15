# Architecture Notes

## High-Level Architecture

```
Application Data
        │
        ▼
Domain Models
        │
        ▼
Mapping Layer
        │
        ▼
XML Builder
        │
        ▼
XML Validator
        │
        ▼
Generated e-Tax XML
```

---

# Design Principles

The implementation follows these principles:

- Single Responsibility Principle
- Separation of Concerns
- Modular Design
- Test-Driven Development
- Explicit Data Mapping

Each layer has a clearly defined responsibility.

---

# Planned Directory Structure

```
etax_xml_generator/

├── cli/
├── domain/
├── mapper/
├── builder/
├── validator/
├── schemas/
├── models/
├── utils/
├── tests/
└── examples/
```

---

# Responsibilities

## Domain

Represents business data independently from XML.

Examples:

- Taxpayer
- Company
- ReturnData

---

## Mapper

Converts business models into XML-compatible structures.

No XML generation occurs here.

---

## Builder

Responsible only for XML construction.

Possible libraries:

- lxml
- ElementTree

---

## Validator

Loads official XSD files and validates generated XML.

Suggested libraries:

- xmlschema
- lxml

---

## CLI

Provides a simple demonstration interface.

Example:

```
python main.py sample.json
```

↓

```
output.xml
```

---

# Error Handling

Validation errors should provide:

- filename
- XPath
- schema location
- human-readable explanation

The goal is to simplify debugging.

---

# Testing Strategy

Planned tests include:

- Unit Tests
- Mapping Tests
- XML Snapshot Tests
- XSD Validation Tests
- Regression Tests

---

# Extensibility

The architecture is designed so that adding a new tax form requires:

1. Define a domain model.
2. Implement a mapper.
3. Define the XML builder.
4. Register the schema.
5. Add tests.

Existing modules should not require modification.

---

# Engineering Philosophy

This repository emphasizes:

- Clear architecture over quick implementation
- Long-term maintainability
- Readable code
- Production-ready engineering practices