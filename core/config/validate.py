from .settings import settings
def validate_settings() -> dict:
    ok = True
    issues = []
    if not settings.app_name:
        ok = False; issues.append('app_name empty')
    if settings.environment not in {'dev','staging','prod'}:
        issues.append('environment not in {dev,staging,prod}')
    return {'ok': ok, 'issues': issues}
