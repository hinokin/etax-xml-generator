"""Mapping layer: convert domain models into an ordered, XML-shaped structure.

Mappers are pure functions. They decide element order, namespaces and attributes
but perform no serialisation — that is the builder's responsibility.
"""
