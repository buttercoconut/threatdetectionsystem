# Placeholder for Redis caching
# In production, this could cache recent events or rule evaluation results

import redis
from ..config import settings

# Assuming Redis is running locally
redis_client = redis.Redis(host="localhost", port=6379, db=0)

# Example: cache an event

def cache_event(event_id: str, data: dict, ttl: int = 300):
    redis_client.setex(event_id, ttl, json.dumps(data))

# Example: retrieve cached event

def get_cached_event(event_id: str):
    data = redis_client.get(event_id)
    if data:
        return json.loads(data)
    return None
