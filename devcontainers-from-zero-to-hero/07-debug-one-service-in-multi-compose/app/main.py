from fastapi import FastAPI
import redis
import os

app = FastAPI()

REDIS_HOST = os.environ.get("REDIS_HOST", "redis")
r = redis.Redis(host=REDIS_HOST, port=6379, decode_responses=True)

@app.get("/")
def root():
    r.incr("hits")
    return {"message": "Hello from FastAPI", "hits": r.get("hits")}

@app.get("/health")
def health():
    return {"redis": r.ping()}
