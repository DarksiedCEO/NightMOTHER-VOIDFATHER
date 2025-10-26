from fastapi import HTTPException, status
from time import time
bucket = {'t':0,'n':0}
import os
RATE_LIMIT_PER_SEC = int(os.getenv('RATE_LIMIT_PER_SEC','60'))

def rate_limit_guard():
    now = int(time())
    if bucket['t'] != now:
        bucket['t'] = now
        bucket['n'] = 0
    bucket['n'] += 1
    if bucket['n'] > RATE_LIMIT_PER_SEC:
        raise HTTPException(status_code=status.HTTP_429_TOO_MANY_REQUESTS, detail='Rate limit')
    return True
