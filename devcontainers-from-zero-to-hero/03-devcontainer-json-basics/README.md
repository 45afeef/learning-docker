# STEP 03 — DevContainer Basics (Single Dockerfile)

**Goal:**  
Let VS Code build, run, and debug the container automatically.

## What you learn
- devcontainer.json
- VS Code runs Docker for you
- Debugging feels local


```
03-devcontainer-json-basics/
├── .devcontainer/
│ ├── devcontainer.json
│ └── Dockerfile
├── app/
│ └── main.py
├── requirements.txt
└── README.md
```


## How to run
1. Open this folder in VS Code
2. Command Palette → **Dev Containers: Reopen in Container**
3. Start app: <br>`python -m uvicorn app.main:app --host 0.0.0.0 --port 8000` <br>or <br>
`python -m debugpy --listen 0.0.0.0:5678 -m uvicorn app.main:app --host 0.0.0.0 --port 8000`
4. Attach debugger
5. Open http://localhost:8000`
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000

---

## What you now have

By the end of Step 03, you **fully understand**:
- Dockerfile vs DevContainer
- Debug ports vs app ports
- Why DevContainers remove friction
- How VS Code “teleports” into containers


#### Why COPY ../ can work in a devcontainer

When using VS Code Dev Containers (or GitHub Codespaces):

The build context is usually set in
.devcontainer/devcontainer.json
Often it’s the project root, not the .devcontainer folder

#### TL;DR (devcontainer version)

COPY ../ works because of build context.
It’s allowed but fragile.
Prefer:`context: ".."`,`COPY app app` (no ../)

### ✅ Devcontainer-specific improvement (nice bonus)

Instead of copying your source code, mount it (this is the devcontainer way):


devcontainer.json
```
{
  "workspaceFolder": "/workspace",
  "mounts": [
    "source=${localWorkspaceFolder},target=/workspace,type=bind"
  ]
}
```

Then your Dockerfile only installs tools & deps:

```
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
```

✨ Result:
* Live code edits
* Faster rebuilds
* No need to rebuild when code changes
