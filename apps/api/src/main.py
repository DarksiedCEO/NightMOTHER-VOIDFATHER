from fastapi import FastAPI
from routes import router
from middleware import install as attach_middleware
from errors import install_errors
app = FastAPI(title='NMVF API', version='0.1.0')
app.include_router(router, prefix='/v1')
attach_middleware(app)

install_errors(app)
@app.get('/livez')
def livez():
    return {'status':'ok'}