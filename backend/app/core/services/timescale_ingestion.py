# Placeholder for TimescaleDB ingestion
# In production, this would write aggregated metrics to TimescaleDB

from sqlalchemy import create_engine, Table, Column, Integer, String, MetaData
from sqlalchemy.orm import sessionmaker
from ..config import settings

engine = create_engine(settings.TIMESCALE_URL)
SessionLocal = sessionmaker(bind=engine)
metadata = MetaData()

# Example table for aggregated metrics
metrics = Table(
    "metrics",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("metric_name", String),
    Column("value", Integer),
    Column("timestamp", String),
)

# Create table if not exists
metadata.create_all(engine)

# Simple function to insert a metric
def insert_metric(name: str, value: int, timestamp: str):
    with engine.connect() as conn:
        conn.execute(metrics.insert().values(
            metric_name=name,
            value=value,
            timestamp=timestamp
        ))
