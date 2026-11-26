# Concept cards

## Python project layout (Stage 0)
- `pyproject.toml` = project metadata, dependencies and tool config in one file (like `.csproj`).
- `.venv/` = isolated per-project Python + packages. Activate with `source .venv/bin/activate`.
- `pip install -e ".[dev]"` = editable install plus dev extras; code changes apply without reinstalling.
- `src/` layout = tests import the installed package, not loose files, which catches packaging bugs early.
- pytest finds `test_*.py` files and `test_*` functions; a plain `assert` is the check.
- `pyproject.toml` is the source of truth; a locked `requirements.txt` is generated from it for Docker later.

## Infrastructure as code: Bicep + azd (Stage 0)
- Declarative: describe the desired state; Azure Resource Manager works out create/update.
- Bicep vs Terraform: Bicep is Azure-only with no state file (Azure is the state); Terraform is multi-cloud with a `.tfstate` to protect.
- Scopes: subscription → resource group → resources. A file has one `targetScope`; a `module` with `scope: rg` deploys one level down.
- Resource type string `Namespace/type@apiVersion`: the API version decides which properties exist. Find it via VS Code autocomplete or the Azure resource reference.
- Incremental mode: renaming = new resource + orphaned old one. `azd down` only deletes what the latest deployment tracks.
- Idempotent: running `azd provision` twice changes nothing the second time.
- Globally unique names (Key Vault, Storage) use `uniqueString(subscription().id, env)`: stable per subscription, different across subscriptions.
- Parameters flow: `azd env` value → `main.parameters.json` → `param` in `main.bicep` → module `params`. A missing value makes azd prompt and save it in `.azure/<env>/config.json`.
- Outputs flow back into `.azure/<env>/.env` (gitignored).
- Control plane vs data plane: Owner manages the storage account but needs a data role to read blobs. `DefaultAzureCredential` = managed identity in Azure, your login locally.
- A budget is an alert, not a cap; cost data lags 8–24 h.

## Tool calling from first principles (Stage 1)
- The model never runs tools. It returns a `function_call` item (`name`, `arguments` as a JSON **string**, `call_id`); my code executes it and sends back `function_call_output` with the same `call_id`.
- The loop: call model → if no `function_call`, return the text → else run each tool, append results, call again. The model is stateless: the whole conversation is re-sent every turn, so tokens grow per turn.
- The model chooses tools from the **name + description + JSON schema** only. Bad description = wrong tool choice. `strict: true` forces the schema; optional params become `["type", "null"]` and stay in `required`.
- Schema property names must match Python parameter names so `fn(**args)` works.
- Never crash on tool failure: unknown tool, bad arguments, or tool exception → return `{"error": ...}` to the model so it can recover or tell the user.
- `max_turns` is a circuit breaker; add time and token limits too.
- A buggy tool doesn't crash the agent, it makes it confidently wrong → unit-test tools separately (instant, free, deterministic) from model behaviour (evals).
- Tools define what the agent *can* do; `instructions` define what it *should* do. Without instructions the model offered capabilities it didn't have (websites, delivery). Specific rules beat vague ones.
- Reasoning models (gpt-5-mini) bill hidden `reasoning_tokens`; tune `reasoning.effort` per task.
- Auth (Stage 1): `OpenAI(base_url=<endpoint>/openai/v1/, api_key=token_provider)` with `DefaultAzureCredential`; no API keys (`disableLocalAuth`). Needs the "Cognitive Services OpenAI User" data-plane role.

## MCP: building a server (Stage 2A)
- MCP = a standard protocol between agents (clients) and tools (servers). Write tools once; any MCP client (Claude Code, Inspector, my agent) can discover and call them. M×N integrations become M+N.
- A server offers **tools** (model decides to call), **resources** (app reads, like files) and **prompts** (user picks templates).
- Transports: **stdio** (client starts the server as a child process; local) vs **Streamable HTTP** (server runs as a web service at `/mcp`; deployed).
- MCP SDK 2.x: `MCPServer` + `@mcp.tool()`. The schema is generated from type hints (types), defaults (optional vs required) and the docstring (description). `Annotated[T, Field(description=...)]` adds per-parameter descriptions.
- Arguments are validated by pydantic before my code runs (invalid id → protocol error).
- Optional = a default in the `def`. `= None` inside a *call* always passes None (silently ignored the price filter).
- A list return is wrapped as `structured_content = {"result": [...]}` (structured content must be an object). A plain `dict` return has no schema → text only; use a typed model for structured output.
- Layering: `catalog.py` (logic, no MCP) vs `server.py` (MCP adapter), like service vs controller. Test both: unit tests on logic, `await mcp.call_tool(...)` tests on the adapter.
- `async def` / `await` = C# `async Task` / `await`. pytest needs `pytest-asyncio` (`asyncio_mode = "auto"`).
- A stdio server run directly in a terminal just waits on stdin; it needs a client (MCP Inspector: `npx @modelcontextprotocol/inspector <command>`).

## Data preparation (Stage 2B)
- Explore before you transform: count rows, fields per row, ids vs files, duplicates, empty values. Every surprise becomes a prep rule (see `DATA.md`).
- `csv.reader` only handles commas inside **quotes**; unquoted commas create extra fields. Fix only when the broken column is known (here always the last).
- Silent bugs are the dangerous ones (`", ".join`, `"Scoks"` falling back to a default, `is` vs `==`). Assert invariants instead of single examples; a test you have never seen fail proves nothing.
- Determinism: seed every random step (`random.Random(seed)`). Python's built-in `hash()` of a string changes per run, so never use it for stored values.
- A simple random sample keeps population proportions (≈70:30 here) on its own; stratified sampling guarantees rare groups.
- Raw → typed contract (`to_catalog_item`): snake_case names, ints, empty → `None`. Downstream code (AI Search, MCP tools) depends on this shape.
- JSONL = one JSON object per line: streamable, appendable, standard for pipelines and eval sets.
- A content hash (`shasum`) is a cheap data-version check: any byte change gives a new hash.
