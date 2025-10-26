def annotate(resp, limit: int | None = None, remaining: int | None = None):
    try:
        if limit is not None:
            resp.headers['X-RateLimit-Limit'] = str(limit)
        if remaining is not None:
            resp.headers['X-RateLimit-Remaining'] = str(remaining)
    except Exception:
        pass
