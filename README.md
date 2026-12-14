# TrendScout

A multi-agent fashion trend platform, built stage by stage as a hands-on AI engineering project.

**Stack:** Python 3.12 · Microsoft Agent Framework · MCP · A2A · FastAPI · Azure (Foundry, Key Vault, Storage, AI Search, Container Apps) · Bicep + `azd`

## What it does (target)

You ask a question like *"What's trending in women's summer footwear under ₹3,000?"*. Specialised agents search a product catalogue over MCP, analyse images, and cooperate over A2A. Together they write a report you can trace end to end.

```
 user ──► API (FastAPI) ──► orchestrator agent
                               │
               ┌───────────────┼────────────────┐
               ▼               ▼                ▼
         catalogue agent   vision agent    trend agent
               │ MCP                          (A2A)
               ▼
       MCP catalogue server ──► data/catalog.jsonl / AI Search
```

See [MAP.md](MAP.md) for the current architecture and [PLAN.md](PLAN.md) for the full plan.

## Progress

| Stage | Topic | Status |
|---|---|---|
| 0 | Foundations: Bicep + `azd` infra, budget alert | ✅ |
| 1 | Tool calling from first principles (Foundry model) | ✅ |
| 2 | Own MCP catalogue server + dataset prep | ✅ |
| 3 | One agent with Agent Framework | ⏳ |
| 4 | Multi-agent orchestration | ⏳ |
| 5 | Vision | ⏳ |
| 6 | A2A: agents as separate services | ⏳ |
| 7 | Evals for agents | ⏳ |
| 8 | Production-grade: API, CI, deploy | ⏳ |
| 9 | Portfolio polish | ⏳ |

## Quick start

```bash
python3.12 -m venv .venv
source .venv/bin/activate && pip install -e ".[dev]"

ruff check . && ruff format --check .   # lint
pytest                                   # tests

python -m trendscout.prep   # download dataset (kagglehub) and write data/catalog.jsonl
python -m mcp_catalog       # run the MCP catalogue server (stdio)
```

### Azure

All infrastructure is in [infra/](infra/) (Bicep) and is deployed with the Azure Developer CLI:

```bash
azd up              # create + deploy everything
azd down --purge    # delete everything (run this when you're done, to stop costs)
```

There are no API keys. Services use Entra ID / managed identity, and secrets live in Key Vault. The budget alert is part of the Bicep.

## Repo layout

```
infra/            Bicep templates (azd)
src/trendscout/   core package (data prep, naming helpers)
src/mcp_catalog/  MCP server exposing catalogue tools
tests/            pytest suite
notebooks/        learning notebooks, one per stage
```

## Project notes

- [PLAN.md](PLAN.md): stages and "done when" criteria
- [MAP.md](MAP.md): architecture boxes
- [DATA.md](DATA.md): dataset source, licence, caveats
- [LEARNING.md](LEARNING.md): concept cards
- [SYNTAX.md](SYNTAX.md): Python ↔ C# cheat sheet

## Data

This project uses [Fashion Product Images (Small)](https://www.kaggle.com/datasets/paramaggarwal/fashion-product-images-small) by Param Aggarwal. Images are downloaded by script and never committed. Prices are synthetic. It's for non-commercial portfolio use only; see [DATA.md](DATA.md).

## License

Code: [MIT](LICENSE). The MIT licence covers this repo's code only, not the dataset or its images, which keep their own terms (see [DATA.md](DATA.md)).
