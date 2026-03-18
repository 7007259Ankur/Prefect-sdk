import os

class Settings:
    PREFECT_API_URL = "http://127.0.0.1:4200/api"
    PREFECT_API_KEY = None

settings = Settings()

# ✅ Apply automatically
os.environ["PREFECT_API_URL"] = settings.PREFECT_API_URL

if settings.PREFECT_API_KEY:
    os.environ["PREFECT_API_KEY"] = settings.PREFECT_API_KEY