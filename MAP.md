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
  SA --> MCP[⬜ MCP catalogue server<br/>Stage 2]
  MCP --> AIS[(⬜ AI Search)]
  MCP --> BLOB[(⬜ Blob Storage)]

  subgraph Azure platform - Stage 0
    KV[⬜ Key Vault]
    AI[⬜ App Insights + Log Analytics]
    ST[⬜ Storage account]
    BUD[⬜ Budget alert]
  end
```

| Box | Code | Input → Output |
|---|---|---|
| Naming convention | `src/trendscout/naming.py` | kind, project, env → resource name |
