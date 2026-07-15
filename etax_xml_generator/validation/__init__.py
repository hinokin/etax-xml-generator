"""Validation layer: validate generated XML against the official NTA XSD set.

The NTA schemas are not strictly XSD-1.0 conformant, so schemas are loaded with
``xmlschema``'s lax build mode. Instance validation itself remains strict.
"""
