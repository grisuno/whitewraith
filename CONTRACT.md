# Canary contract

Frozen in P0. Changing anything here invalidates every artifact pack and rule.

## Token

```
WW-CANARY-<SCENARIO>-<PROFILE>-<NONCE8>
```

- `SCENARIO`: uppercase scenario id (`S01`).
- `PROFILE`: uppercase execution profile, dashes removed (`A`, `B`, `CEXEC`, `CREFLECT`).
- `NONCE8`: 8 lowercase hex chars, fresh per run.
- Regex: `^WW-CANARY-[A-Z0-9]+-[A-Z0-9]+-[0-9a-f]{8}$`.
- Extraction stops at the first character outside `[A-Za-z0-9-]`, so a suffix
  like `::v1` is not part of the token.
- Every candidate that starts with the prefix but violates the contract is
  reported as a `canary.rejected` oracle event (max 8) and never becomes the
  run canary.

Implemented in `oracle/canary.py`. The runner substitutes the token into the
scenario payload template (`@CANARY@`, `@SCENARIO@`, `@PROFILE@`, `@NONCE@`)
and the launcher discovers it from the compiled source itself.

## Invariants

1. The prefix `WW-CANARY-` never changes.
2. Exactly one token per run (scenario x profile).
3. The token must appear in every artifact of the run: source, assembly,
   CVM module, ELF image, oracle manifest.
4. The token must be found in process memory for every profile. A manifest
   with zero `canary.hit` events is a failed run. Exception: profile `H`
   (host-multiproc, S09) records `file:` hits from the driver dump directory
   instead, because the driver spawns several short-lived processes and memory
   sampling is not wired for H yet.
5. A rule may only claim detection of a WhiteWraith artifact if it matches the
   canary or a byte sequence derived from the same artifact. Network-only rules
   are exempt.
6. Canaries are ground truth, never a detection target by themselves:
   `WW_Canary` rules validate the harness, not the threat.

## Manifest binding

The signed manifest records the token and every hit:

```json
"canaries": [{"id": "WW-CANARY-S01-CEXEC-4933b140",
              "hits": [{"where": "mem:memfd", "addr": "0x7f...", "perms": "r-xp"}]}]
```

Signature: `ssh-keygen -Y sign -n whitewraith-manifest` (ed25519).
