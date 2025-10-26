from pathlib import Path
def _list(root: str):
    p = Path(root)
    return sorted([d.name for d in p.iterdir() if d.is_dir()]) if p.exists() else []
def all_agents():
    return {'nightmother': _list('agents/nightmother'), 'voidfather': _list('agents/voidfather')}
