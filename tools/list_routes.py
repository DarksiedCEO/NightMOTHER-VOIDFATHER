from fastapi.routing import APIRoute
from api import app
routes = [r for r in app.routes if isinstance(r, APIRoute)]
for r in sorted(routes, key=lambda x: x.path):
    print(r.path, ','.join(r.methods))
