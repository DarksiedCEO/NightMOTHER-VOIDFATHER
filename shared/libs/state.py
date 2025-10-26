STORE = {}
def kv_set(k: str, v):
    STORE[k] = v; return True
def kv_get(k: str):
    return STORE.get(k)
def kv_del(k: str):
    return STORE.pop(k, None) is not None
