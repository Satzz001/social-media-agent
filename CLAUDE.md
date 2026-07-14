# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

Uses `uv` for package management (Python 3.14).

```bash
# Install deps
uv sync

# Add a dependency
uv add <package>

# Run entrypoint
uv run python main.py

# Run a notebook (from repo root)
uv run jupyter notebook notebooks/

# Run a single script/module
uv run python -m src.<module>
```

No test suite yet. No lint config yet.

## Environment

Copy `.env.example` → `.env` and fill values before running anything. Config is loaded via `config/settings.py` (a `REDDIT` settings object is already referenced in notebooks).

Required keys:
- `OPENROUTER_API_KEY` — LLM calls go through OpenRouter, not OpenAI directly
- `REDDIT_*` — praw OAuth credentials (script-type Reddit app)
- `LINKEDIN_*` — LinkedIn developer app credentials + access token
- `BLOTATO_API_KEY` — Instagram posting via Blotato (alternative: direct Meta Graph API)

## Architecture

LangGraph agent targeting Reddit, LinkedIn, and Instagram. Intended flow:

```
main.py → src/graph/ (LangGraph StateGraph) → src/nodes/ (per-platform actions) → src/clients/ (API wrappers)
```

- **`src/clients/`** — thin wrappers over platform APIs: Reddit (praw), LinkedIn (requests), Instagram (Blotato or Meta Graph API)
- **`src/nodes/`** — LangGraph node functions; each node calls a client and returns state updates
- **`src/graph/`** — assembles nodes into a `StateGraph`, defines edges/conditions
- **`config/settings.py`** — loads `.env` into typed settings objects (e.g. `REDDIT`, `LINKEDIN`)
- **`notebooks/`** — exploratory scratchpads; use `sys.path.append("../")` to import from `src/` and `config/`

All `__init__.py` files and `main.py` are currently empty stubs — the graph and clients have not been implemented yet.
