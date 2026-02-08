FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app/ app/

CMD ["sleep", "infinity"]
# 💡 We don’t start FastAPI here — VS Code will launch it via launch.json.
# In real project you need to use Separate Dockerfile for devcontainer and production
# One inside the .devcontainer folder while the other inside the root file