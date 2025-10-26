import json
from pathlib import Path
def write_flags(mapping: dict, path: str = 'docs/flags.json') -> bool:
    try:
        p = Path(path); p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(mapping, indent=2), encoding='utf-8')
        return True
    except Exception:
        return False
