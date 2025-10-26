DEFAULT_RULES = {
  'mode': 'monitor',
  'blocks': []
}
def evaluate(payload: dict) -> dict:
    return {'ok': True, 'action': 'allow', 'rules': DEFAULT_RULES}
