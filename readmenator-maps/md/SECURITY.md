# Security policy

## What WhiteWraith is

A defensive research harness: it reproduces a known offensive pattern in a
lab, records ground truth, and validates detections. It is not a weaponized
implant and does not ship a delivery mechanism.

## Hard non-goals

- No persistence, no lateral movement, no credential access, no exfiltration.
- No AV/EDR bypass development. Windows telemetry (Sysmon/ETW/AMSI) is
  **observed**, never evaded.
- No real C2 infrastructure is required or bundled. LazyOwn/lazyc2 integration
  is a lab channel for shipping oracle manifests.
- The reflective loader and memfd exec profiles exist only to produce
  telemetry; treat binaries produced here as malware-adjacent test artifacts.

## Running safely

- Use the `lab/` container or a disposable VM for artifact packs.
- `host + netns` is for development only; official packs are generated in a VM.
- Never run scenarios on a machine you do not own.
- Artifacts contain executable memory dumps: handle as untrusted input.

## Known limitations of the lab C2 channel

WhiteWraith reuses LazyOwn's `lazyc2.py` wire protocol instead of designing a
new one. In a lab that is deliberate - the harness measures an existing
ecosystem - but these properties are inherited, not fixed:

- **Unauthenticated encryption.** The envelope is AES-256-CFB with a random
  IV: confidential, but not AEAD. Ciphertext is malleable and the plaintext
  has no integrity check. The optional `X-Signature` HMAC covers the
  ciphertext body only, and only when a rat key is configured.
- **Static, replayable authenticator.** `X-Signature` is
  `HMAC-SHA256(rat_key, raw_body)`. GET polls carry an empty body, so every
  poll with the same rat key carries the same signature. There is no
  timestamp, nonce or sequence number: a captured request can be replayed.
- **Server authentication is off by default.** Both `ww_beacon` and
  `ww/lazyc2_link.py` default to `verify_tls=False` (`SSL_VERIFY_NONE` in
  OpenSSL, `CERT_NONE` in Python) because lab C2s use self-signed
  certificates. Anyone on the path can impersonate the C2. `--verify-tls`
  opts in; pass a verifying context in Python.
- **Shared static secrets.** The AES key and rat key are long-lived files
  (`sessions/key.aes`, `payload.json`), not per-session credentials.

Do not expose the C2 or collector to an untrusted network, and do not treat
this channel as production-grade. Hardening (AEAD, per-request signatures,
pinned certificates) is out of scope for the harness; see
`docs/spec/lazyc2.md`.

## Reporting

Open an issue at https://github.com/grisuno/whitewraith/issues for
vulnerabilities in the harness itself (parsers, collectors, rule engine).

## Supported versions

| Version | Supported |
|---|---|
| 0.x (pre-release) | best effort |
