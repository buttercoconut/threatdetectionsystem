import os

# Database URLs (PostgreSQL for metadata, InfluxDB placeholder)
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://user:pass@localhost:5432/threatdb")
TS_DB_URL = os.getenv("TS_DB_URL", "influxdb://localhost:8086/threatdb")

# FastAPI settings
class Settings:
    DEBUG: bool = os.getenv("DEBUG", "false").lower() == "true"
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "info")

settings = Settings()
