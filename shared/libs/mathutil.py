def isum(values):
    try:
        return int(sum(values or []))
    except Exception:
        return 0
