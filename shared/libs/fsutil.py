from pathlib import Path
def path_exists(p: str) -> bool:
    try:
        return Path(p).exists()
    except Exception:
        return False
