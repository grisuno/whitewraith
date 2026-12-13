# Detection advisories

One advisory per change that makes a previously validated rule change verdict:
new execution profile, new tasking mode, JIT change in CVM, new miniGCC/ld ABI,
or a schema bump.

Naming: `ADV-YYYYMMDD-<short-slug>.md`. Use `ADVISORY-TEMPLATE.md`, and list the
affected rules with their before/after verdicts per profile.

Advisories are evidence of the differential matrix moving - not failures.
