import debugpy
from flask import Flask

debugpy.listen(("0.0.0.0", 5678))
print("Waiting for debugger...")
debugpy.wait_for_client()

app = Flask(__name__)

@app.route("/")
def hello():
    return "Debug me!"

app.run(host="0.0.0.0", port=5000)
