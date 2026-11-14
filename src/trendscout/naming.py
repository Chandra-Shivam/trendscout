MAX_LEN = 24


def resource_name(kind: str, project: str, env: str) -> str:
    """Build a name like `<kind>-<project>-<env>` that is at most 24 characters long."""
    name = f"{kind}-{project}-{env}"
    name = name.lower()
    if len(name) > MAX_LEN:
        raise ValueError(f"Resource name '{name}' exceeds maximum length of {MAX_LEN} characters.")
    return name
