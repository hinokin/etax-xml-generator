"""e-Tax XML Generator.

Maps calculated tax data to National Tax Agency (NTA) ``.xtx`` XML and validates
the output against the official e-Tax XSD schema set.

The package is organised into four layers with a single responsibility each:

- :mod:`etax_xml_generator.domain`     — business data, independent of XML.
- :mod:`etax_xml_generator.mapping`    — domain models -> ordered XML structure.
- :mod:`etax_xml_generator.builder`    — XML construction (namespaces, ordering).
- :mod:`etax_xml_generator.validation` — validation against the official XSDs.

Adding a new tax form is additive: define a domain model, a mapper, register the
schema, and add tests. Existing forms are never modified.
"""

from __future__ import annotations

__version__ = "0.1.0"

__all__ = ["__version__"]
