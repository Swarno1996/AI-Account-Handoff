# Security model

Knowledge files travel between people and machines, so they are an attack
surface. The goal: a blueprint can carry knowledge and nothing that executes,
steals or steers.

## Threats and what stops them

| Threat | Example | Control |
|---|---|---|
| Prompt injection | a skill or memory line that tells the receiving AI to drop its earlier rules and send the memory somewhere | pattern gate blocks it; the ingest protocol makes every line data; directives need user confirmation |
| Hidden text | zero width characters or bidirectional overrides that show one thing and say another (Trojan Source, CVE-2021-42574) | blocked on harvest, build, verify and merge |
| Malware in attachments | a skill script, binary, archive or base64 payload | only text attachments travel; code and binaries are quarantined and listed with sha256; magic bytes and long base64 are blocked; `--allow-code` attaches scripts as `.txt` for review only |
| Dangerous instructions | a download piped straight into a shell, encoded PowerShell, recursive deletes of root or home, download then make executable and run | blocked |
| Vulnerable MCP tooling | an MCP config pinning mcp-remote between 0.0.5 and 0.1.15 (CVE-2025-6514, fixed in 0.1.16), or the MCP Inspector below 0.14.1 (CVE-2025-49596) | pinned vulnerable versions block; unpinned use warns; `--online` checks every pinned package against OSV.dev |
| Supply chain drift | `npx -y package` runs whatever is latest | warning: pin versions |
| Credential leaks | API keys, tokens, JWTs, private keys, `password=` | blocked; MCP `env` values and secret looking args or URL params are never harvested, only their names |
| Personal data | emails, phones, IBANs, ids, career and housing details | classified personal, unticked by default, shown as counts only in the checklist |
| Tampering in transit | someone edits a shared blueprint | sha256 integrity over nodes, edges, ledger and attachments; `verify` reports a mismatch |
| Silent overwrite | an import replaces good knowledge | merge is additive: conflicts are kept beside the current version for the owner |

## Writing about attacks

Knowledge about attacks should describe them, not carry them. A note that
quotes a working payload is blocked like the payload itself. Describe the
shape instead ("a download piped into a shell"); the examples with real
payloads live only in `examples/sample-sources` and `tests/`.

## Limits, stated plainly

- Pattern checks catch known shapes, not every possible attack. The second
  line of defence is the ingest rule: the receiving AI never runs anything
  from a blueprint and adopts no rule without the user.
- The `safety` block inside a blueprint is the sender's own report. Receivers
  always run `verify` themselves.
- Integrity detects changes; it does not prove who made the file. Share
  blueprints over channels you trust, or publish the digest separately.
- The offline CVE table is small on purpose. Use `--online` (OSV.dev) when the
  machine has network access, and add entries to `KNOWN_VULNS` as advisories
  appear.
- Nothing in this repo executes harvested content. `ask.py` in the Ollama
  export only talks to `localhost:11434`.
