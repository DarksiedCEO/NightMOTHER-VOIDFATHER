VAULT = {'demo_secret':'super-secret-value'}
def get_secret(name: str) -> str | None:
    return VAULT.get(name)
