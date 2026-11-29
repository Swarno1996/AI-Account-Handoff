# AI Account Handoff

Move what one AI learned with you into any other AI: Claude to Claude,
ChatGPT or Cursor to Claude, a work account to a personal one, a teammate's
assistant, or a local Ollama model. It is the account level successor to
[Handoff pill](https://github.com/Swarno1996/Handoff-pill), built on
[Atlas Mapper](https://github.com/Swarno1996/Atlas-Mapper).

```
sources ──harvest──> inventory ──checklist──> your select boxes ──build──> blueprint ──export──> Claude | ChatGPT | Cursor | Ollama | AGENTS.md
 memory, chats,        candidates,     personal unticked,          graph + ledger,       verify on arrival,
 skills, MCP,          stable ids,     blocked items locked        integrity hash,       additive merge
 rules, Modelfiles     security gate                               security gate
```

## What it carries

Procedures, solved problems (symptom, root cause, fix), tool and platform
limits, decisions, standing rules, skills (text), MCP servers and tools
(names, purpose, how they were used; never credentials), designs and repos
with the design taste behind them (reference points, accepted and rejected
directions, `DESIGN.md` and `TASTE.md`), facts and open threads. Each is a node in a knowledge graph with a ledger of
changes, so the receiver adds it on top of its own knowledge without
overwriting anything.

## Use with Claude

Install the skill: download this repo as a ZIP and upload it as a skill in
Claude.ai (Settings, Capabilities, Skills), or clone it into
`~/.claude/skills/ai-account-handoff` for Claude Code. Then say:

> generate your knowledge for transfer

Claude collects what it can reach, shows the checklist, asks what is missing,
builds the blueprint, checks it and sends the files for your destination.
To receive, upload a `*.blueprint.md` and say "ingest this".

## Use anywhere else

Any agent that reads `AGENTS.md` (Cursor, Codex, Copilot, Windsurf, Gemini)
follows the same protocol. Or run it yourself:

```bash
python3 scripts/handoff.py harvest ~/exports/chatgpt ~/code/myproject ~/claude-memory --out inventory.json
python3 scripts/handoff.py checklist inventory.json --out checklist.md --html checklist.html
python3 scripts/handoff.py build inventory.json --select selection.json --label work --out work.blueprint.json
python3 scripts/handoff.py verify work.blueprint.json
python3 scripts/handoff.py export work.blueprint.json --to ollama,claude --out export
python3 scripts/handoff.py merge mine.blueprint.json theirs.blueprint.md --plan plan.md --write merged.json
python3 scripts/handoff.py map mine.blueprint.json theirs.blueprint.md --out atlas    # Atlas Mapper
python3 scripts/handoff.py safety anything.md --online                                 # gate alone, OSV.dev lookup
```

Python 3.8+, standard library only. Where each tool keeps its data:
[references/sources.md](references/sources.md).

## Safety

Shared knowledge must not become shared malware. Every harvest, build,
merge and export runs a gate that blocks secrets, hidden and bidirectional
Unicode (CVE-2021-42574), prompt injection, dangerous shell commands,
encoded payloads, executable attachments, and pinned vulnerable MCP packages
(mcp-remote CVE-2025-6514, MCP Inspector CVE-2025-49596). Skill scripts never
travel; they are listed with sha256 hashes. Personal data starts unticked.
Blueprints carry a sha256 integrity digest, and receivers verify before
ingesting. Threat model and limits: [references/security.md](references/security.md).

## Repo

```
SKILL.md                Claude skill: GENERATE and INGEST
AGENTS.md               the same protocol for any other agent
scripts/handoff.py      harvest, checklist, build, verify, safety, export, merge
scripts/atlas.py        Atlas Mapper 1.0.0 (map, discover, validate, merge), bundled
references/             format, sources per AI tool, security model
examples/sample-sources synthetic Claude, ChatGPT, Cursor, MCP, skill and Ollama inputs,
                        including a poisoned skill and a vulnerable MCP pin the gate blocks
examples/out            what the pipeline produced from them
tests/                  python3 -m unittest discover tests
```

MIT licence.
