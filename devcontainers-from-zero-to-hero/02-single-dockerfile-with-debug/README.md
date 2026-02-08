# STEP 02 — Single Dockerfile with Debugging - Debugging inside Docker

## What you learn
- debugpy
- Attaching VS Code debugger to a container
- Path mappings

**Goal:**  
Debug code running *inside* Docker using VS Code **Attach Debugger**.

```
02-single-dockerfile-with-debug/
├── app/
│ └── main.py
├── requirements.txt
├── Dockerfile
├── .vscode/
│ └── launch.json
└── README.md
```

## Run
```bash
docker build -t step02 .
docker run -p 8000:8000 -p 5678:5678 step02
```

## Steps to Debug
* Open this folder in VS Code
* Set a breakpoint in main.py
* Run Attach to Docker (debugpy)
* Visit http://localhost:8000
