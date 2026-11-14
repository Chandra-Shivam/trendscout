# TrendScout: a multi-agent fashion trend platform

**Goal:** a production-grade, multi-agent system on Azure. A user asks *"oversized blazer trends"*, a coordinator agent runs specialist agents (some in parallel), and the user gets a short trend report with validated images, sources and recommendations.

Based on a real Upwork brief ("Multi-Agent Fashion Trend Platform on Azure"), rebuilt as a generic portfolio project.

**What you'll learn:** tool calling · MCP (building a server and using one) · multi-agent orchestration (sequential, concurrent, coordinator) · A2A · vision models · evals for agents · Azure (Azure OpenAI / Foundry, Container Apps, Key Vault, managed identity, App Insights) · infrastructure as code · CI/CD with an eval gate.

**Stack:** Python 3.12 · Microsoft Agent Framework 1.x (`pip install agent-framework`; Foundry client lives in `agent_framework.foundry`) · MCP Python SDK 2.x (`mcp`) · A2A Python SDK 1.x (`a2a-sdk`) · FastAPI · Microsoft Foundry models (Responses API) · Azure Blob Storage · Azure AI Search · Azure Container Apps · Key Vault · Application Insights (OpenTelemetry) · Bicep + `azd` · GitHub Actions

---

## Ground rules

- **Learning loop:** each new concept gets a diagram, a runnable notebook example, an exercise with tests, and a note on where it fits in `MAP.md`. Concept notes live in `LEARNING.md`.
- **One new concept per stage.** Each stage ends with something that runs and is committed.
- **Everything on Azure is created by code** (Bicep/`azd`), never by clicking in the portal. `azd up` builds the whole environment; `azd down` removes it. Switching to a new subscription means running the same files there.
- **Cost guardrails from day one:** budget alert, `min replicas 0`, `max replicas 1–2`, smallest SKUs, and `azd down` when not in use.
- **No company data or code** in this repo.
- **Files that grow with the project:** `MAP.md` (architecture), `LEARNING.md` (concept cards), `SYNTAX.md` (Python ↔ C#), `EXPERIMENTS.md` (eval results), `RUNBOOK.md` (operations).

## Data: avoid scraping

The original brief scrapes Google/Bing images. For a public portfolio, that raises copyright and terms-of-service issues, and the Bing Search APIs were retired on 11 August 2025. Instead:

- **Primary catalogue:** *Fashion Product Images (Small)* (Kaggle, ~44k products: image + `productDisplayName`, `articleType`, `baseColour`, `gender`, `season`, `usage`). Load a **~5k-product subset** into Blob Storage and Azure AI Search. It has no price column, so `load_catalog.py` adds a deterministic synthetic `price_inr`.
  - Licence: confirm the licence on the Kaggle page before Stage 2 and record it in `DATA.md`. Images come from a retailer, so: non-commercial portfolio use only, never commit images to the repo (download them in a script), credit the dataset in the README.
- **Vision eval images (Stage 5):** *Fashionpedia* (annotations CC BY 4.0) as a second source of labelled match / no-match images. It's useful because these are real-world photos, not studio shots.
- **Optional, later:** one web-search tool for trend articles, text only: *Grounding with Bing Search* (a Foundry Agent Service tool, priced per call, no raw results) or a search API whose terms allow it (for example Brave Search API).

---

## Stage 0: Foundations (1–2 days)

**Concepts:** project layout, virtual environments, `pyproject.toml`, pytest, IaC basics (Bicep vs Terraform, why `azd`).

**Build**
- Repo skeleton, `CLAUDE.md`, `.gitignore`, `.claude/settings.json` (deny `.env`), `MAP.md`, `SYNTAX.md`, `LEARNING.md`.
- `infra/main.bicep` (`targetScope = 'subscription'`): resource group, Key Vault, Log Analytics + App Insights, Storage account, and a **budget with email alert** (`Microsoft.Consumption/budgets`). Prefer Azure Verified Modules (`br/public:avm/...`) over hand-written resources. Deploy with `azd up`, then `azd down --purge`, then `azd up` again (`--purge` avoids Key Vault soft-delete name clashes).

**Done when:** the empty environment, including the budget alert, can be created and deleted with one command each.

**Interview question:** "Why infrastructure as code instead of the portal?"

---

## Stage 1: Tool calling, from first principles (1 day)

**Concepts:** how a model chooses a tool, JSON schemas for arguments, your code executes the tool, validating arguments, the tool-call loop.

**Build**
- Notebook: a raw tool-calling loop using the `openai` SDK's **Responses API** against a Foundry model deployment, with two fake tools (`search_products`, `get_product`) and no framework.
- Break-it experiments: a wrong argument type, a tool that raises an error, a model asking for a tool that doesn't exist.

**Done when:** you can draw the tool-call sequence diagram from memory and explain who executes the tool.

---

## Stage 2: Build your own MCP server (2 days)

**Concepts:** what MCP is (agent ↔ tools, standard protocol), tools / resources / prompts, transports (stdio vs **Streamable HTTP**), why a standard matters. Use MCP Python SDK **2.x**: the server class is `MCPServer` (`from mcp.server import MCPServer`). It was `FastMCP` in v1, so older tutorials will be out of date.

**Build**
- `mcp_catalog/`: an MCP server exposing `search_products(query, filters)`, `get_product(id)` and `get_image_url(id)` over the catalogue.
- Load the dataset subset into Blob Storage + Azure AI Search (index created by code). Start on the **Free** Search tier (one per subscription, small storage limit, so keep the subset small and use reduced embedding dimensions). Basic doesn't scale to zero, so add it only when needed and `azd down` it when idle.
- Tests for each tool; try the server from an MCP client (for example Claude Code or the MCP Inspector).

**Done when:** an external MCP client can list and call your tools.

**Interview question:** "Tell me about an MCP server you built. What did it let the agent do?" (asked word for word in a real Upwork posting)

---

## Stage 3: One agent with the framework (1–2 days)

**Concepts:** Microsoft Agent Framework basics (`Agent`, `FoundryChatClient`, instructions, tools), connecting an agent to an MCP server (`MCPStreamableHTTPTool` / stdio tool), sessions and conversation state.

**Build**
- A **Search agent** that answers "find me oversized blazers under ₹3,000" by calling your MCP tools (price comes from the synthetic `price_inr`).
- Tracing with OpenTelemetry → App Insights. Look at a trace; compare it with your LangSmith experience.

**Done when:** one agent answers via MCP tools, and you can read its trace.

---

## Stage 4: Multi-agent orchestration (2–3 days)

**Concepts:** coordinator (supervisor) pattern, concurrent (fan-out / fan-in), sequential, handoff; the framework's **Workflows** (graph-based, with checkpointing and pause/resume); when to use an agent vs plain code.

**Build** (agents, each with a narrow job):

| Agent | Job |
|---|---|
| **Coordinator** | Understands the request, plans, delegates, assembles the report |
| **Search** | Finds candidate products and images via MCP |
| **Vision Validation** | Checks each image really matches the query, with a confidence score |
| **Text Analysis** | Writes the trend insight from validated items |
| **Recommendation** | Suggests complementary items (complete the look) and cheaper/similar alternatives, all as real catalogue IDs |

- Search first, then Vision Validation **fanned out per image (concurrent)**, then Text Analysis and Recommendation **in parallel** (both use only validated items), then the coordinator assembles the report.
- Build it as a framework **Workflow** (explicit graph), with the coordinator as an agent inside it. Interview angle: a deterministic graph where the order is known, an LLM planner only where it isn't.
- Every report item cites the product IDs it came from (grounding, like MedInfo).

**Done when:** one query produces a full report, and the trace shows the parallel branches.

**Interview question:** "Which orchestration pattern did you use, and why not a single agent?"

---

## Stage 5: Vision (1–2 days)

**Concepts:** multimodal models, image inputs (URLs vs bytes), structured outputs for image checks, accuracy vs cost vs latency.

**Build**
- Vision agent returns `{matches: bool, confidence, reason}` per image.
- A labelled set of 50–100 images (match / no match) to measure **vision accuracy**. Target from the brief: 95%.

**Done when:** vision accuracy is measured and recorded in `EXPERIMENTS.md`.

---

## Stage 6: A2A, agents as separate services (2 days)

**Concepts:** A2A (agent ↔ agent across services and frameworks) vs MCP (agent ↔ tool); agent cards (how an agent describes itself); when splitting an agent into its own service is worth it.

**Build**
- Move the **Vision Validation** agent into its own service, exposed over **A2A**.
- The coordinator calls it over A2A instead of in-process.
- A2A 1.0 is stable (Linux Foundation). The framework's `agent-framework-a2a` package uses `a2a-sdk` 1.x and has hosting helpers that generate the agent card. Check the release notes for the exact API before starting.

**Done when:** two separately deployed agents cooperate over A2A, visible as one trace (W3C trace context propagated across the call).

**Interview question:** "What's the difference between MCP and A2A?"

---

## Stage 7: Evals for agents (2 days)

**Concepts:** **trajectory evals** (right agents and tools, right order, right arguments), outcome evals (report quality via LLM judge), latency budgets, cost per request.

**Build**
- Golden set of 30–40 queries with expected agents/tools and expected report qualities, including vague queries, out-of-scope queries and prompt injections.
- Metrics: trajectory accuracy, vision accuracy, judge score, p50/p95 latency (target: under 10 s), tokens and cost per report.

**Done when:** one command runs all evals and writes a row to `EXPERIMENTS.md`.

---

## Stage 8: Production-grade (3–4 days)

**Build**
- **API:** FastAPI with streaming progress ("Searching… Validating 12 images…"), request validation, timeouts, retries with backoff, idempotent requests.
- **Security:** Entra ID authentication (or API keys to start), **managed identity** everywhere, secrets only in **Key Vault**, no keys in code or images, rate limiting per user.
- **Deployment:** Container Apps for the API, the MCP server and the A2A vision agent; all defined in Bicep (`host: containerapp` in `azure.yaml`, `azd-service-name` tag on each app); `azd up` deploys everything. The MCP server is internal-only ingress, or protected with MCP's OAuth-based authorization if it's exposed.
- **CI auth:** GitHub Actions logs in to Azure with **OIDC federated credentials** (`azd pipeline config`), so no stored secrets.
- **CI/CD:** GitHub Actions: lint → tests → evals → build → deploy. **The deploy is blocked if eval scores drop** (eval gate).
- **Operations:** App Insights dashboard (latency per agent, errors, cost), alerts on error rate and latency, `RUNBOOK.md` (how to deploy, roll back, rotate secrets, respond to an alert).

**Done when:** a new subscription can go from empty to running with `azd up`, and a bad change is blocked by CI.

---

## Stage 9: Portfolio (1–2 days)

- README: problem, architecture diagram, agent responsibilities, MCP vs A2A, eval results, latency and cost, limitations.
- 2–3 minute demo video: a query, live agent progress, the report, a trace.
- Upwork portfolio item, LinkedIn post, and mock interview on the system.

---

## Estimated time

About **3–4 weeks** at a steady pace, longer than the earlier projects because of the production-grade scope. Each stage is usable on its own, so progress is never lost if you pause.
