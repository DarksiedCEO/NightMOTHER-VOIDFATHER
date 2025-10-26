import json
from pathlib import Path
def write_cache(data: dict, path: str = 'docs/AGENTS.cache.json'):
    p = Path(path); p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(data, indent=2), encoding='utf-8')
def read_cache(path: str = 'docs/AGENTS.cache.json') -> dict:
    p = Path(path)
    if not p.exists(): return {}
    try:
        return json.loads(p.read_text(encoding='utf-8'))
    except Exception:
        return {}
