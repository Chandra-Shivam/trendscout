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
