from fastapi import FastAPI
from fastapi.middleware.gzip import GZipMiddleware
from fastapi.middleware.cors import CORSMiddleware
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import Response
import uuid

def _get_inc():
    try:
        from core.telemetry.metrics import inc as _inc
        return _inc
    except Exception:
        def _noop(name: str):
            pass
        return _noop

def _get_audit_write():
    try:
        from core.telemetry.audit import write as _write
        return _write
    except Exception:
        def _noop(event: str, meta=None):
            pass
        return _noop

class RequestIDMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        rid = str(uuid.uuid4())
        request.state.request_id = rid
        inc = _get_inc()
        audit_write = _get_audit_write()
        try:
            inc('request_total')
            inc('endpoint:' + request.url.path)
        except Exception:
            pass
        resp: Response = await call_next(request)
        try:
            audit_write('request', {'rid': rid, 'path': request.url.path})
        except Exception:
            pass
        resp.headers['X-Request-ID'] = rid
        try:
            from core.security.rate_limit import RATE_LIMIT_PER_SEC as _lim
            # remaining is unknown here; set -1 as sentinel
            resp.headers['X-RateLimit-Limit'] = str(_lim)
            resp.headers['X-RateLimit-Remaining'] = '-1'
        except Exception:
            pass
        return resp

def install(app: FastAPI) -> None:
    app.add_middleware(RequestIDMiddleware)
    app.add_middleware(GZipMiddleware)
    app.add_middleware(
        CORSMiddleware,
        allow_origins=['*'], allow_credentials=True,
        allow_methods=['*'], allow_headers=['*'],
    )
