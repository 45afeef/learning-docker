from fastapi import FastAPI
import time

app = FastAPI()

@app.get("/")
def read_root():
    time.sleep(1)
    return {"message": "Hello from FastAPI inside Dev Container 🚀"}
