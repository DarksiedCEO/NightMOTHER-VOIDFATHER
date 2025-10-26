STORE = {}
def backup(name: str, data: dict) -> bool:
    STORE[name] = data
    return True
def restore(name: str) -> dict:
    return STORE.get(name, {})
