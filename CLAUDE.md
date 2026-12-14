# TrendScout

Multi-agent fashion trend platform: Python 3.12, Microsoft Agent Framework, MCP, A2A, FastAPI, Azure.
Full plan and stages: `PLAN.md`. Work one stage at a time; don't start a stage until asked.

## Commands
Stages that don't exist yet are marked with the stage that adds them.

- Setup: `source .venv/bin/activate && pip install -e ".[dev]"`
- Lint: `ruff check . && ruff format --check .`
- Test: `pytest`
- Evals: `python -m evals.run` (Stage 7; writes a row to `EXPERIMENTS.md`)
- Prepare catalogue data: `python -m trendscout.prep` (writes `data/catalog.jsonl`)
- MCP server: `python -m mcp_catalog` (Stage 2)
- API: `uvicorn api.main:app --reload` (Stage 8)
- Azure: `azd up` (create/deploy) · `azd down --purge` (delete everything)

## Azure rules
- Every Azure resource is defined in `infra/` (Bicep) and deployed with `azd`. Never create or change resources in the portal or with ad-hoc `az` commands.
- A new subscription must work with just `azd up`. If a change needs a manual step, it's not done.
- Secrets go in Key Vault. Use managed identity, not keys, for service-to-service access.

## Cost guardrails
- Budget alert stays in Bicep. Container Apps: `minReplicas: 0`, `maxReplicas` 1-2. Smallest SKUs (AI Search Free tier first).
- Remind the user to run `azd down --purge` at the end of a session that deployed anything.
- Flag any change that adds an always-on cost before making it.

## Project files (keep them updated)
- `README.md`: public front page; update the Progress table and Quick start at the end of each stage.
- `MAP.md`: architecture boxes; update when a component is added or changed.
- `LEARNING.md`: one concept card per new concept.
- `SYNTAX.md`: one line per new Python syntax: Python | C# | example.
- `EXPERIMENTS.md`: one row per eval run (date, change, metrics).
- `RUNBOOK.md`: deploy, roll back, rotate secrets, respond to alerts.
- `DATA.md`: dataset source, licence, caveats.

## Gotchas
- Never commit `.env`, `.azure/`, or dataset images. Images are downloaded by script, not stored in git.
- Dataset is for non-commercial portfolio use only; see `DATA.md`.
- Library APIs moved in 2026 (Agent Framework Foundry client, MCP SDK 2.x `MCPServer`, a2a-sdk 1.x). Check current docs, not old tutorials.
- No company data or code in this repo.
