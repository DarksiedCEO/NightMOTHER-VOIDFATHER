CACHE = {}
def put(k,v): CACHE[k]=v; return True
def get(k): return CACHE.get(k)
def clear(): CACHE.clear(); return True
