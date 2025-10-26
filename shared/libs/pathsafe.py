from pathlib import Path
def safe_read(rel: str, max_bytes: int = 65536) -> dict:
    p = Path(rel)
    if not p.exists() or not p.is_file():
        return {'ok': False, 'reason': 'missing'}
    b = p.read_bytes()
    if len(b) > max_bytes:
        return {'ok': False, 'reason': 'too_large'}
    try:
        s = b.decode('utf-8')
    except Exception:
        return {'ok': False, 'reason': 'binary'}
    return {'ok': True, 'content': s}
