# 06 – Multi-Service Compose (FastAPI + Redis)

**Goal**
Run multiple services in a Dev Container using Docker Compose:
* FastAPI app (Python)
* Redis (external dependency)
You’ll debug only the FastAPI service, while Redis runs alongside it.

**What you’ll learn**
* Defining multiple services in docker-compose.yml
* Choosing which service VS Code attaches to
* Communicating between services via Docker networks
* Debugging one service in a multi-container setup

**Folder Structure** 
```
06-multi-service-compose/
├── .devcontainer/
│   ├── devcontainer.json
│   └── docker-compose.yml
├── .vscode/
│   └── launch.json
├── app/
│   └── main.py
├── Dockerfile
└── requirements.txt
```

## How to run

1. Open the folder in VS Code
2. Reopen in Container
3. Docker Compose starts:
    * app container
    * redis container
4. Start debugger: FastAPI (Multi-Service)
5. Open `http://localhost:8000`

### Try it

* Refresh / multiple times → hits increments
* Visit /health
* Set breakpoint in root()
* Reload browser → breakpoint hits 🎯

#### Key takeaways
* Dev Containers can run many services
* VS Code attaches to one service
* Other services:
    * run headless
    * provide dependencies
* Networking is automatic via service names

#### Common pitfalls (worth calling out in lesson)
* ❌ localhost inside containers
* ❌ exposing unnecessary ports
* ❌ debugging inside dependency services
* ✅ service name = hostname