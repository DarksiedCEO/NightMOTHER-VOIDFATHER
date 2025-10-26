import time
_START = time.monotonic()
def uptime_seconds():
    return int(time.monotonic() - _START)
