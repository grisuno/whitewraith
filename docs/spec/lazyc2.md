# lazyc2 integration

The collector can ship oracle manifests to a running
[LazyOwn](https://github.com/grisuno/LazyOwn) C2 (`lazyc2.py`) without changes
to the server.

## Wire contract (from lazyc2.py)

- Poll: `GET /command/<client_id>` (alias `/api/poll/<client_id>`).
- Report: `POST /command/<client_id>` or `POST /report/`.
- Envelope: `base64(IV(16) || AES-256-CFB(key, IV, plaintext))`, key from
  `sessions/key.aes` (32 bytes).
- `X-Signature: HMAC-SHA256(rat_key, raw_body).hexdigest()` is sent on every
  request when a rat key is configured - including GET polls, where lazyc2
  validates the HMAC over the empty body. `--rat-key` accepts a literal,
  `@payload.json` (resolved through LazyOwn's `load_payload`, which unseals
  the credential vault and applies `LAZYOWN_*` env overrides), or
  `WW_LAZYC2_RAT_KEY`.
- Report JSON must carry the beacon fields: `client`, `command`, `output`,
  `pid`, `hostname`, `ips`, `user`, `discovered_ips`, `result_portscan`,
  `result_pwd`.

## Client

`ww/lazyc2_link.py`:

```sh
bin/ww lazyc2 --url https://127.0.0.1:443 --client-id ww-S01-A \
  --rat-key @/path/to/LazyOwn/payload.json \
  --manifest artifacts/S01/<stamp>/A/manifest.json
bin/ww run --scenario S01 --lazyc2-url https://127.0.0.1:443
```

`LazyC2Link.report()` builds the required JSON, encrypts it, posts it, and
`report_manifest()` sends a summary of a signed manifest.

TLS verification is off by default (LazyOwn lab C2 uses self-signed certs);
pass a verifying context in code when a real certificate exists. This
channel is not authenticated or replay-protected: see the "Known limitations"
section of `SECURITY.md` before exposing it beyond a lab.

## Lazyaddon

`exports/lazyown/whitewraith.yaml` registers the harness as a LazyOwn addon
(`lazyaddons/`), so it is installable/updatable via the marketplace:

```
lazyaddon_creator https://github.com/grisuno/whitewraith
# or copy exports/lazyown/whitewraith.yaml into LazyOwn/lazyaddons/
```

## Not in scope

WhiteWraith does not implement beacon tasking over lazyc2 (command queue ->
implant). The link is one-way telemetry for the oracle, which keeps the
harness non-weaponized.
