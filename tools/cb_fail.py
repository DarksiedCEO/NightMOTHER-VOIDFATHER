import sys, json
from core.orchestration.loader import load_and_run
key=sys.argv[1] if len(sys.argv)>1 else 'default'
print(json.dumps(load_and_run('voidfather','circuit_breaker', {'key':key,'action':'failure'}), indent=2))
