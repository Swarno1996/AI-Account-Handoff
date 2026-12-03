<p align="center">
  <img src="assets/plate-1-the-move.jpg" alt="A cyanotype blueprint of two buildings. Building A, the account you used, has rooms for memory, chats, skills, MCP and tools, and rules and designs; its personal room is hatched and stays behind. A blueprint sheet travels from A, past a gold VERIFIED stamp, into Building B, the receiving AI, where the incoming rooms are drawn dashed beside its own untouched rooms." width="100%" />
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/licence-MIT-1f4a7c?style=flat" alt="MIT licence" /></a>
  &nbsp;
  <a href="CHANGELOG.md"><img src="https://img.shields.io/badge/version-1.1.1-1f4a7c?style=flat" alt="Version 1.1.1" /></a>
  &nbsp;
  <img src="https://img.shields.io/badge/python-3.8%2B%2C%20stdlib%20only-1f4a7c?style=flat" alt="Python 3.8 or newer, standard library only" />
  &nbsp;
  <img src="https://img.shields.io/badge/gate-secrets%20%C2%B7%20injections%20%C2%B7%20CVEs-b8892f?style=flat" alt="Security gate: secrets, injections, known CVEs" />
</p>

**AI Account Handoff** moves what one AI learned with you into any other AI: Claude to Claude,
ChatGPT or Cursor to Claude, a work account to a personal one, a teammate's
assistant, or a local Ollama model. It is the account level successor to
[Handoff pill](https://github.com/Swarno1996/Handoff-pill), built on
[Atlas Mapper](https://github.com/Swarno1996/Atlas-Mapper).

Think of your AI account as a building. It started empty, and a year of work
added rooms, walls and furniture. This tool draws the blueprint of that
building, leaves the private rooms out, checks the drawing at the gate, and
rebuilds the rest inside another AI without knocking down anything already
standing there.

## The way through

<p align="center">
  <img src="assets/plate-2-the-way-through.jpg" alt="Floor plan of five rooms in a row, each with its command as a dimension line above it: harvest, checklist, build, verify, export. Sources enter on the left (Claude memory, ChatGPT export, Cursor rules, MCP configs, skills, Modelfiles); the checklist room shows ticked boxes and one hatched personal box; the gate room has a barrier and a PASSED stamp; five arrows leave the export room for Claude, ChatGPT, Cursor, Ollama and AGENTS.md." width="100%" />
</p>

| Room | Command | What happens |
|---|---|---|
| 1 Harvest | `harvest` | reads memory, chats, rules, skills, MCP configs and Modelfiles from any AI into one inventory, each item with a stable id |
| 2 Checklist | `checklist` | select boxes in markdown or an offline HTML page; personal items start unticked and show only as counts |
| 3 Build | `build` | the ticked items become a blueprint: a graph of what was learned plus a log of every change, sealed with a sha256 digest |
| 4 Gate | `verify` | blocks secrets, hidden text, prompt injection, shell commands, executables and known CVEs; nothing blocked can be ticked back in |
| 5 Export | `export` | one sheet written for the receiver: Claude, ChatGPT, Cursor, Ollama or `AGENTS.md` |

## What it carries

Procedures, solved problems (symptom, root cause, fix), tool and platform
limits, decisions, standing rules, skills (text), MCP servers and tools
(names, purpose, how they were used; never credentials), designs and repos
with the design taste behind them (reference points, accepted and rejected
directions, `DESIGN.md` and `TASTE.md`), facts and open threads. Each is a
node in a knowledge graph with a ledger of changes, so the receiver adds it
on top of its own knowledge without overwriting anything.

<p align="center">
  <img src="assets/plate-3-renovation.jpg" alt="A renovation drawing of the receiving AI. Existing rooms have heavy walls and stay as they are; new rooms are drawn thin and added with their source; a room whose id already exists is outlined in a ghost line and skipped; a conflicting room is drawn beside the existing one under a YOU DECIDE stamp. The legend lists existing, new, same id, conflict, and demolish, which is crossed out: nothing is overwritten." width="100%" />
</p>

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
scripts/atlas.py        Atlas Mapper (map, discover, validate, merge), bundled
references/             format, sources per AI tool, security model
examples/sample-sources synthetic Claude, ChatGPT, Cursor, MCP, skill, design and Ollama inputs,
                        including a poisoned skill and a vulnerable MCP pin the gate blocks
examples/out            what the pipeline produced from them
assets/                 the three plates; assets/source redraws them
tests/                  python3 -m unittest discover tests
```

The plates are drawn in code with a hand pen kit adapted from
[Design Atlas](https://github.com/Swarno1996/Design-Atlas): every line swells
and tapers like ink, and the lettering is Architects Daughter (SIL Open Font
Licence). The reference point and how it became each drawing are in
[assets/source/REFERENCES.md](assets/source/REFERENCES.md).

MIT licence.
