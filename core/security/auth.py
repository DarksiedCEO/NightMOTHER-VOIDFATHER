import os
from fastapi import Header, HTTPException, status
from typing import Optional
def token_guard(authorization: Optional[str] = Header(None)):
    expected = os.getenv('API_TOKEN','dev-token')
    if not authorization or not authorization.startswith('Bearer '):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Missing token')
    token = authorization.split(' ',1)[1]
    if token != expected:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail='Invalid token')
    return {'sub':'nmvf','scopes':['core']}
