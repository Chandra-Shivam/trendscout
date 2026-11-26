# Architecture map

Boxes are added as each stage builds them. ✅ = exists, ⬜ = planned.

```mermaid
flowchart LR
  U[User] --> API[⬜ FastAPI<br/>Stage 8]
  API --> WF[⬜ Workflow + Coordinator<br/>Stage 4]
  WF --> SA[⬜ Search agent<br/>Stage 3]
  WF --> VA[⬜ Vision agent<br/>Stage 5, A2A in Stage 6]
  WF --> TA[⬜ Text Analysis<br/>Stage 4]
  WF --> RA[⬜ Recommendation<br/>Stage 4]
  SA --> MCP[✅ MCP catalogue server<br/>Stage 2A: fake data, stdio]
  MCP --> AIS[(⬜ AI Search)]
  MCP --> BLOB[(⬜ Blob Storage)]

  subgraph Azure platform - Stage 0
    KV[✅ Key Vault]
    AI[✅ App Insights + Log Analytics]
    ST[✅ Storage account]
    BUD[✅ Budget alert]
    AIF[✅ Foundry + gpt-5-mini]
  end
```

| Box | Code | Input → Output |
|---|---|---|
| Naming convention | `src/trendscout/naming.py` | kind, project, env → resource name |
| Resource group | `infra/main.bicep` (subscription scope) | env name, location → `rg-trendscout-<env>` |
| Platform resources | `infra/resources.bicep` (module, RG scope) | env, location, tags, budget email → KV, Storage, Log Analytics, App Insights, budget |
| Foundry + model | `infra/resources.bicep` (`aif-<token>`, deployment `gpt-5-mini`, role for the deployer) | Entra token → Responses API at `<endpoint>/openai/v1/` |
| Raw tool-calling loop (prototype) | `notebooks/01_tool_calling.ipynb` (`run_agent`, `execute_tool`) | question → model ⇄ tools loop → grounded answer |
| Catalogue logic | `src/mcp_catalog/catalog.py` (`search_products`, `get_product`) | query, max price / id → products (fake list now; AI Search in 2D) |
| Catalogue prep | `src/trendscout/prep.py` (`fix_row`, `load_products`, `price_inr`) | `styles.csv` + image ids → clean product dicts; id + articleType → deterministic `price_inr` |
| MCP server | `src/mcp_catalog/server.py`, run with `python -m mcp_catalog` (stdio) | MCP `tools/list`, `tools/call` → generated schemas, validated calls |
| azd wiring | `azure.yaml`, `infra/main.parameters.json` | azd env values → Bicep params; Bicep outputs → `.azure/<env>/.env` |

Naming: RG-unique resources use `<abbr>-trendscout-<env>`; globally unique ones (Key Vault, Storage) use `<abbr><token>` where `token = uniqueString(subscription().id, env)`.
