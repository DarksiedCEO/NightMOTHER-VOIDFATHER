import os, json
from pathlib import Path
def load_flags() -> dict:
    flags = {}
    # env: FLAG_<NAME>=1
    for k,v in os.environ.items():
        if k.startswith('FLAG_'):
            flags[k[5:].lower()] = v in ('1','true','yes','on')
    # file overlay: docs/flags.json
    p = Path('docs/flags.json')
    if p.exists():
        try:
            data = json.loads(p.read_text(encoding='utf-8'))
            if isinstance(data, dict): flags.update({str(k).lower(): bool(v) for k,v in data.items()})
        except Exception:
            pass
    return flags
