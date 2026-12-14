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
| `Counter(x for x in items)` | `GroupBy(x => x).ToDictionary(g => g.Key, g => g.Count())` | `Counter(len(r) for r in rows)` |
| generator `f(x) for x in items` (no brackets) | lazy `IEnumerable` via `Select` | `all(len(r) == 10 for r in fixed)` |
| `{f(x) for x in items}` (set comprehension) | `items.Select(f).ToHashSet()` | `{r[0] for r in rows}` |
| `a - b` (set difference) | `a.Except(b)` | `csv_ids - image_ids` |
| `sorted(items)` | `items.OrderBy(x => x).ToList()` | `sorted(no_image)` (strings sort as text!) |
| `r[:9]` / `r[9:]` (slicing) | `r.Take(9)` / `r.Skip(9)` | `r[:9] + [",".join(r[9:])]` |
| `list + [item]` | `list.Concat(new[] { item })` | `sliced + [result]` |
| `sep.join(parts)` | `string.Join(sep, parts)` | `",".join(rest)` |
| `all(...)` | `.All(...)` | `all(len(r) == 10 for r in fixed)` |
| no `return` → returns `None` | like using a `void` method's result | `len(fix_row(r))` → TypeError |
| `x[-1][9]` (nested index) | jagged array `x[^1][9]` | `bad[-1][9]` |
| `next(iterator)` | `enumerator.MoveNext(); enumerator.Current` | `header = next(reader)` |
| `low, high = pair` (tuple unpacking) | `var (low, high) = pair;` | `low, high = PRICE_RANGES.get(t, DEFAULT_RANGE)` |
| `d.items()` / `d.values()` | `foreach (var kv in dict)` / `dict.Values` | `for name, (low, high) in PRICE_RANGES.items():` |
| `[*a, b]` (unpack into new list) | `a.Append(b).ToList()` | `[*PRICE_RANGES.items(), ("DEFAULT", DEFAULT_RANGE)]` |
| `assert cond, "msg"` | `Assert.True(cond, "msg")` | `assert low % 100 == 99, f"{name} low={low}"` |
| `random.Random(seed)` | `new Random(seed)` | `random.Random(product_id).randint(low, high)` |
| `a // b` (integer division) | `a / b` on ints | `price // 100 * 100 + 99` |
| `a and b` short-circuits | `a && b` | second check never runs if first is False |
| `...` as a body placeholder | `throw new NotImplementedException()` | `def load_products(...): ...` |
| `continue` | `continue` | `if r[0] not in image_ids: continue` |
| `dict(zip(keys, values))` | `keys.Zip(values).ToDictionary(p => p.First, p => p.Second)` | `dict(zip(header, r))` |
| pytest fixture param `tmp_path` | xUnit fixture / temp dir injected by name | `def test_x(tmp_path): (tmp_path / "a.csv").write_text(...)` |
| `x in set` needs a hashable `x` (not a list) | `HashSet<string>.Contains(string)` | `r[0] in image_ids`, not `r in image_ids` |
| `a if cond else b` (ternary) | `cond ? a : b` | `int(p["year"]) if p["year"] else None` |
| `x or default` | `string.IsNullOrEmpty(x) ? default : x` | `p["usage"] or None` |
| `{**d, "k": v}` (copy + override) | record `with { K = v }` | `{**RAW, "year": ""}` |
| `==` (value) vs `is` (same object) | `==` vs `ReferenceEquals` | use `is` only for `None`: `x is None` |
| `[p for p in items if cond]` (filter) | `items.Where(p => cond).ToList()` | `[p for p in products if p["masterCategory"] in KEEP]` |
| `rng.sample(items, n)` | `items.OrderBy(_ => rng.Next()).Take(n)` | `random.Random(42).sample(kept, 5000)` |
| `_name` (leading underscore) | `private` by convention only | `def _p(id_, category):` |
| `a & b` / `a \| b` (set intersect / union) | `a.Intersect(b)` / `a.Union(b)` | `csv_ids & image_ids` |
| `set(items)` (type constructor, not a method) | `new HashSet<T>(items)` | `set(["1", "1", "2"])` → `{"1", "2"}` |
| `set()` = empty set; `{}` = empty **dict** | `new HashSet<T>()` vs `new Dictionary<K,V>()` | `seen = set()` |
