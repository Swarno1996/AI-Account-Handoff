# ai-blueprint format, v1.1

Compatible with Atlas Mapper and ai-blueprint 1.0. Version 1.1 adds
`integrity`, `safety` and per node `quarantined`; readers of 1.0 ignore them.

```json
{
  "format": "ai-blueprint", "version": "1.1",
  "id": "bp_<label>_<yyyymmdd>", "created": "<ISO UTC>", "title": "...",
  "source": {"system": "claude.ai", "account_label": "work", "surfaces": ["memory", "chatgpt", "cursor", "skill"]},
  "scope": {"included": ["projects/gtm"], "excluded": ["people (personal) (9)"], "gaps": ["..."]},
  "nodes": [{
    "id": "k_<12 hex>", "kind": "procedure", "domain": "projects/gtm", "title": "...", "body": "...",
    "confidence": "stated|observed|derived", "sensitivity": "internal|public|personal",
    "provenance": [{"type": "memory|chatgpt|cursor|skill|notes|...", "ref": "where it came from", "date": "YYYY-MM"}],
    "quarantined": [{"name": "scripts/x.py", "sha256": "...", "bytes": 123, "why": "code"}]
  }],
  "edges": [{"from": "k_...", "to": "k_...", "rel": "uses|part_of|fixes|depends_on|refines|contradicts|replaces|related"}],
  "ledger": [{"seq": 1, "at": "<ISO>", "op": "add|amend|retire|merge", "node": "k_...", "note": "..."}],
  "attachments": [{"name": "SKILL.md", "node": "k_...", "content": "text only"}],
  "integrity": {"algo": "sha256", "covers": ["nodes", "edges", "ledger", "attachments"], "digest": "..."},
  "safety": {"tool": "ai-account-handoff 1.0.0", "checked": "<ISO>", "blocking": 0, "warnings": 1}
}
```

Kinds: procedure, casebook, environment, decision, directive, fact, tool,
connector, skill, repo, glossary, open_thread.

Node id: `"k_" + sha1(kind + "|" + norm(domain) + "|" + norm(title))[:12]`;
`norm` lowercases, turns every run of non alphanumerics into one space, trims.
Same knowledge, same id, on any account and in any AI, which is what makes
merges additive.

Integrity digest: sha256 of
`json.dumps({nodes, edges, ledger, attachments}, sort_keys=True, ensure_ascii=False, separators=(",", ":"))`.

Two carriers: `name.blueprint.json`, or `name.blueprint.md` (readable
sections, then the JSON in a fenced block tagged `json blueprint`).

The floor plan is `nodes` plus `edges`. The renovation log is `ledger`,
which records every add, change, retirement and merge in order, so another
account can replay the history on top of its own.
