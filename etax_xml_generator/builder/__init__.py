"""Builder layer: serialise the mapped structure into namespace-qualified XML.

The NTA schemas use ``elementFormDefault="qualified"``, so element order and
namespace prefixes are load-bearing. The builder keeps output deterministic.
"""
