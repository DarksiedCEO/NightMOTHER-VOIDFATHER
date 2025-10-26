from fastapi import HTTPException, status
def ensure_json_content(content_type: str | None):
    if not content_type or 'application/json' not in content_type.lower():
        raise HTTPException(status_code=status.HTTP_415_UNSUPPORTED_MEDIA_TYPE, detail='Content-Type must be application/json')
