from importlib.util import spec_from_file_location, module_from_spec
from pathlib import Path
def load_and_run(family: str, name: str, payload: dict | None = None):
    root = Path('agents')/family/name/'scripts'/'run.py'
    if not root.exists():
        return {'ok': False, 'error': 'not_found'}
    spec = spec_from_file_location(f'{family}.{name}.run', root)
    mod = module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(mod)
    fn = getattr(mod, 'run', None)
    if not callable(fn):
        return {'ok': False, 'error': 'no_run'}
    return fn(payload or {})
