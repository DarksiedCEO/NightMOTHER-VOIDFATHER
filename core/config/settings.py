import os
class Settings:
    def __init__(self):
        self.app_name = os.getenv('APP_NAME','NMVF API')
        self.version = os.getenv('APP_VERSION','0.1.0')
        self.environment = os.getenv('ENVIRONMENT','dev')
settings = Settings()
