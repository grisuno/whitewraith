# Schema versioning

`whitewraith.oracle/v1` is the manifest schema (`oracle/schema/v1.json`).
Additive changes only within a major version:

- **allowed in v1:** new event `type` values, new optional event fields, new
  optional manifest fields.
- **requires v2:** removing/renaming a field, changing a field's meaning,
  changing the canary contract, changing the WWT1 header layout.

Rules for a schema bump:

1. Add `oracle/schema/v2.json`; never edit the frozen v1 file.
2. Keep the validator able to read every version ever produced
   (`ww.manifest.validate` dispatches on the `schema` field).
3. Old artifacts stay readable: artifact packs are immutable evidence.
4. Record the bump in `advisories/` when old rules change verdict because of
   it.

The current schema id is pinned in `oracle/schema/v1.json` (`$id`) and
`ww/manifest.py` (`SCHEMA_ID`); the tasking frame is pinned in
`docs/spec/tasking.md`. `VERSION.json` only carries the release version and is
managed by deploynator. `tests/spec_check.py` verifies that the specs and the
implementation agree.
