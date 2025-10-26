from pathlib import Path
def validate_agent(family: str, name: str) -> dict:
    base = Path('agents')/family/name
    ok = True; issues = []
    if not (base/'scripts'/'run.py').exists(): ok=False; issues.append('missing scripts/run.py')
    if not (base/'prompts'/'system.txt').exists(): ok=False; issues.append('missing prompts/system.txt')
    return {'ok': ok, 'issues': issues}
