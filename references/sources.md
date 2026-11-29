# Getting knowledge out of each AI tool

`handoff.py harvest` recognizes each format below by its shape, so put the
files in any folder and pass the folder.

| Tool | What to collect | Recognized as |
|---|---|---|
| Claude (claude.ai) | Memory: ask Claude to write each memory file into `work/claude-memory/` (frontmatter plus `- [stated]` lines). Chats: Settings, Privacy, Export data gives `conversations.json`. Skills: your skill folders. | Claude memory file; Claude export (`chat_messages`); skill (folder with `SKILL.md`) |
| Claude Desktop | `claude_desktop_config.json` (macOS `~/Library/Application Support/Claude/`, Windows `%APPDATA%\Claude\`) | MCP config (`mcpServers`) |
| Claude Code | `CLAUDE.md` files, `~/.claude/skills/*`, `.mcp.json` | rules, skills, MCP config |
| ChatGPT | Settings, Data controls, Export gives a zip with `conversations.json`. Memory: Settings, Personalization, Manage memories; copy the list into `chatgpt-memories.txt`, one per line. Custom instructions: paste into a `.md` file. | ChatGPT export (`mapping`); memory list (`*memor*.txt`); notes |
| Cursor | Project `.cursor/rules/*.mdc`, `.cursorrules`, `AGENTS.md`, `.cursor/mcp.json`, global `~/.cursor/mcp.json` | rules; MCP config |
| VS Code, Copilot | `.vscode/mcp.json` (`servers`), `.github/copilot-instructions.md` | MCP config; rules |
| Windsurf, Zed | `.windsurfrules`; Zed `settings.json` (`context_servers`) | rules; MCP config |
| Ollama | `Modelfile` (FROM and SYSTEM) | directive |
| Gemini, others | saved info or instructions copied into a `*memories.txt` or `.md` file | memory list; notes |
| Design Atlas projects | `DESIGN.md`, `TASTE.md`, `REFERENCES.md` in each project root | decisions, standing design rules, reference points (one node per `##` section) |
| Any AI | an earlier `*.blueprint.json` or `*.blueprint.md` | blueprint nodes, deduplicated by id |

Chat exports become review items (unticked) and transcripts in
`<workdir>/chats/`. Raw chats are too noisy to ship. Have the AI distill them
into notes with one `##` per lesson, then harvest the notes.

## Putting it into the receiving AI

| Receiver | Export target | What to do |
|---|---|---|
| Claude, another account or teammate | `claude` | Upload the `.blueprint.md` and say "ingest this"; with the skill installed Claude verifies and merges into memory. In a Project, add it as project knowledge. |
| ChatGPT | `chatgpt` | Paste `custom_instructions.txt` into custom instructions, say each line of `memories.txt` or upload `knowledge.md` to a Project or GPT. |
| Cursor | `cursor` | Copy `.cursor/` into the project root. Directive groups apply always; others on demand. |
| Ollama | `ollama` | `ollama create handoff -f Modelfile`, then `ollama run handoff`, or `python3 ask.py "question"` for retrieval over `knowledge.jsonl`. |
| Anything that reads AGENTS.md | `agents` | Put `AGENTS.md` in the project root. |
