"""Domain layer: typed representations of tax-form data, independent of XML.

Nothing in this package imports ``lxml`` or ``xmlschema``. Models validate their
own business rules (required fields, dates, enumerations) and raise
:class:`etax_xml_generator.domain.errors.DomainValidationError` on failure.
"""
