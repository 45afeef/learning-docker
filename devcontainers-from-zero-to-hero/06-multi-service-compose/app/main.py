from fastapi import FastAPI
import redis

app = FastAPI()

# Redis service name = hostname
r = redis.Redis(host="redis", port=6379, decode_responses=True)

@app.get("/")
def root():
    r.incr("hits")
    return {"message": "Hello from FastAPI", "hits": r.get("hits")}

@app.get("/health")
def health():
    return {"redis": r.ping()}
