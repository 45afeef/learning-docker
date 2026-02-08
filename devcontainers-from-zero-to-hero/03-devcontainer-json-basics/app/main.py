import debugpy
from fastapi import FastAPI

debugpy.listen(("0.0.0.0", 5678))
print("Waiting for debugger...")
debugpy.wait_for_client()


app = FastAPI()

@app.get("/")
def read_root():
    text = "Hello from DevContainer 🚀"
    return {"message": text}
