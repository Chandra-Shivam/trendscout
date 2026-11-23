# Python ↔ C#

| Python | C# equivalent | Example |
|---|---|---|
| f-string | `$"..."` interpolation | `f"{kind}-{env}"` |
| `s.lower()` | `s.ToLower()` | `name.lower()` |
| `len(x)` | `x.Length` / `x.Count` | `len(name) > 24` |
| `raise ValueError("msg")` | `throw new ArgumentException("msg")` | `raise ValueError("too long")` |
| type hints `x: str` / `-> str` | parameter / return types (not enforced at runtime) | `def f(kind: str) -> str:` |
| `from pkg.module import name` | `using Namespace;` + class reference | `from trendscout.naming import resource_name` |
| `assert cond` (pytest) | `Assert.True(cond)` | `assert name == "kv-x-dev"` |
| `with pytest.raises(E):` | `Assert.Throws<E>(() => ...)` | `with pytest.raises(ValueError): f()` |
| `os.environ["X"]` | `Environment.GetEnvironmentVariable("X")` but throws `KeyError` if missing | `os.environ["AZURE_OPENAI_ENDPOINT"]` |
| `d.get("X")` | `TryGetValue` / returns `None` if missing | `os.environ.get("DEBUG")` |
| keyword arguments `f(a=1)` | named arguments `f(a: 1)` | `client.responses.create(model=MODEL, input="hi")` |
| `{"k": "v"}` dict | `Dictionary<string, object>` | `reasoning={"effort": "minimal"}` |
| `from x import A, B` | `using` + two types | `from openai import OpenAI` |
| `d["key"]` (dict access) | `dict["key"]` (not a property) | `product["name"]` |
| `for x in items:` | `foreach (var x in items)` | `for product in CATALOG:` |
| `a in b` (strings) | `b.Contains(a)` (case-sensitive) | `"blazer" in name.lower()` |
| `x is None` | `x == null` | `max_price_inr is None or ...` |
| `list.append(x)` | `list.Add(x)` | `results.append(product)` |
| `int \| None` | `int?` | `max_price_inr: int \| None` |
| `-> list[dict]` | returns `List<Dictionary<...>>` | `def f() -> list[dict]:` |
| `json.loads(text)` | `JsonSerializer.Deserialize(text)` | `args = json.loads(item.arguments)` |
| `[f(x) for x in items]` (list comprehension) | LINQ `items.Select(x => f(x)).ToList()` | `[p["id"] for p in results]` |
| `list[-1]` | `list[^1]` | `response.output[-1]` |
| `try:` / `except E as e:` | `try { } catch (E e) { }` | `except TypeError as e: return {"error": str(e)}` |
| `key in d` (dict) | `d.ContainsKey(key)` | `if name not in TOOL_FUNCTIONS:` |
| `f(**d)` (spread dict into named args) | no direct equivalent; like named args from a dictionary | `fn(**{"query": "x", "max_price_inr": None})` |
| `{"a", "b"}` = set (unordered, no keys) | `HashSet<string>` | `{"red", "blue"}` (not a dict!) |
| `x: T` outside a call = type hint only | declaration without assignment | `instructions: str` stores nothing |
| `"""multi-line"""` | raw string `"""..."""` / `@"..."` | `INSTRUCTIONS = """..."""` |
| `for i in range(n):` | `for (int i = 0; i < n; i++)` | `for turn in range(max_turns):` |
| `if not items:` (empty list is falsy) | `if (items.Count == 0)` | `if not calls: return ...` |
| `json.dumps(obj)` | `JsonSerializer.Serialize(obj)` | `json.dumps(result)` |
| `@decorator` above a `def` | attribute like `[HttpGet]` | `@mcp.tool()` |
| `Annotated[T, Field(description=...)]` | parameter attribute `[Description("...")] T x` | `query: Annotated[str, Field(description="...")]` |
| default in `def f(x: int \| None = None)` | optional parameter `int? x = null` | `max_price_inr: ... = None` |
| `async def` / `await` | `async Task` / `await` | `result = await mcp.call_tool(...)` |
| `python -m package` (runs `__main__.py`) | `dotnet run` on a project | `python -m mcp_catalog` |
