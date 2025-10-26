import json
def pretty(obj) -> str:
    return json.dumps(obj, indent=2, sort_keys=True)
