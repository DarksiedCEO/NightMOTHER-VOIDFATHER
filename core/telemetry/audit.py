from datetime import datetime
records = []
def write(event: str, meta: dict | None=None):
    records.append({'ts': datetime.utcnow().isoformat()+'Z', 'event': event, 'meta': meta or {}})
def tail(n:int=50):
    return records[-n:]
