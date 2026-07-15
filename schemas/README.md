# Official NTA schemas (not redistributed)

This directory holds the **official National Tax Agency (NTA) e-Tax XSD schemas**
used for validation. They are **intentionally not committed** to this repository.

**Why:** the official schema set is published by the NTA and its redistribution
terms are not clearly permissive. Rather than vendoring ~34,000 government XSD
files into a public repo, this project references them locally and keeps them out
of version control (see the `.gitignore` entry for `schemas/**`).

## How to provide the schemas locally

1. Obtain the official schema package from the NTA e-Tax specification site.
2. Extract it so the relative directory structure is preserved, for example:

   ```
   schemas/
   ├── general/   General.xsd, zeimusho.xsd, zeimoku.xsd, ITreference.xsd, ...
   ├── shohi/     RSH0050-002.xsd, SHD010-001.xsd, ...
   └── somu/      SOZ-001.xsd, ...
   ```

   Only the files transitively referenced by the target form are required; the
   relative paths (e.g. `../general/General.xsd`) must resolve.

Once present, the XSD-validation tests run and validate generated output against
the real official schemas. When the schemas are absent (e.g. on CI), those tests
are skipped with a clear reason, while linting, type checks and unit tests still
run.
