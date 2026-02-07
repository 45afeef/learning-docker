from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    message = "Hello with live debugging!"
    return {"message": message}
