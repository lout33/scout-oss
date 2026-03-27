# Scout OSS

Mission-driven web scout that scans multiple sources, follows promising leads, and writes structured markdown briefs.

It is built for people who want a local, markdown-first research agent instead of another chat wrapper.

## What works today

- autonomous run planning
- exploration loop with tool calls
- markdown brief generation
- local memory file for dedupe across runs
- working adapters: Hacker News, GitHub, Jina Reader

## What is still limited

- many adapters are not ported yet: `exa`, `reddit`, `youtube`, `tavily`, `gemini`, `linkedin`, `lobsters`, `x`
- GitHub trending is approximated through the GitHub Search API
- best experience right now is technical signal scanning with the working adapters

## Install

```bash
git clone https://github.com/lout33/scout-oss.git scout-oss
cd scout-oss
pip install -r requirements.txt
cp .env.example .env
```

If you already downloaded or copied the folder, just start at:

```bash
cd scout-oss
pip install -r requirements.txt
cp .env.example .env
```

Then edit `.env` and add what you actually use.

Minimum useful setup:

- `SCOUT_MODEL=gpt-5.4`
- Codex auth via `codex login --device-auth`

Optional:

- `ANTHROPIC_API_KEY` if you want Anthropic instead of Codex
- `JINA_API_KEY` if you want higher-rate Jina Reader access
- `GITHUB_TOKEN` if you want higher-rate GitHub API access

## Model support

Scout can run with three backends:

- `gpt-*` models through Codex auth
- Anthropic models through `ANTHROPIC_API_KEY`
- Bedrock-hosted Anthropic models through `AWS_BEARER_TOKEN_BEDROCK`

Examples:

- `SCOUT_MODEL=gpt-5.4`
- `SCOUT_MODEL=claude-sonnet-4-6`
- `SCOUT_MODEL=claude-haiku-4-5-20251001`
- `SCOUT_MODEL=sonnet`
- `SCOUT_MODEL=haiku`

How selection works:

- if the model starts with `gpt-` and Codex auth exists, Scout uses Codex
- else if `AWS_BEARER_TOKEN_BEDROCK` is set, Scout uses Bedrock
- else if `ANTHROPIC_API_KEY` is set, Scout uses Anthropic directly

Set the model either in `.env`:

```bash
SCOUT_MODEL=gpt-5.4
```

or per run:

```bash
python agent.py --model gpt-5.4 --mission "Find 3 interesting technical signals from today" --tokens 5000
python agent.py --model claude-sonnet-4-6 --mission "Find open-source agent tooling worth tracking" --tokens 5000
```

## Direct CLI usage

Quick run:

```bash
python agent.py --mission "Find 3 interesting technical signals from today" --tokens 5000
```

Low-cost helper:

```bash
./quick.sh --mission "Find 2 interesting GitHub repos from this week"
```

Standard run:

```bash
./scout.sh --tokens 20000 --mission "Find open-source agent tooling worth tracking"
```

Three parallel scans:

```bash
./daily.sh --tokens 10000
```

Loop mode:

```bash
./scout.sh --tokens 10000 --interval 60 --loop --mission "Track daily technical signals"
```

## Output

By default Scout writes briefs to:

- `./inbox/`

You can change that with:

- `SCOUT_OUTPUT_DIR`

Other useful env vars:

- `SCOUT_CONTEXT_DIR`
- `SCOUT_MEMORY_FILE`
- `SCOUT_LOOP_INTERVAL_MINUTES`
- `SCOUT_MODEL`

## OpenCode skill usage

You can also install or copy this repo as an OpenCode skill.

Expected layout:

```text
scout-oss/
  SKILL.md
  agent.py
  scout.sh
  quick.sh
  daily.sh
  adapters/
```

Then run it through the skill entrypoint or use the commands directly from the repo folder.

## Example missions

- `Find 3 interesting technical signals from the last 48 hours`
- `Find open-source AI tooling shipped this week`
- `Find grants, fellowships, or programs with real deadlines`
- `Find builders publishing concrete experiments in public`

## Working adapters

- `adapters/hn/scripts/hn.py`
- `adapters/github/scripts/githunt.py`
- `adapters/jina/scripts/jina_read.py`

## Repo map

- `agent.py` - core scout engine
- `scout.sh` - standard wrapper
- `quick.sh` - cheap helper
- `daily.sh` - three parallel missions
- `templates/missions/` - reusable mission prompts
- `examples/sample-brief.md` - sample output shape
- `SKILL.md` - OpenCode skill entry

## First-time sanity check

After install, this should work:

```bash
python agent.py --mission "Use hn_front, github_trending, and jina_read to find 2 interesting technical signals from today and write a brief." --tokens 2500
```

If setup is correct, Scout writes a markdown brief to `inbox/`.
