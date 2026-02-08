# 07 – Debug One Service in Multi-Service Compose (Production + Debug Dockerfiles)

**Goal**
* Run a multi-service project (FastAPI + Redis)
* Use separate Dockerfiles for production vs debugging
* Debug only the Python app while other services run normally
* Use VS Code launch.json for container debugging

## Folder structure
```
07-debug-one-service-in-multi-compose/
├── .devcontainer/
│   ├── devcontainer.json
│   └── docker-compose.override.yml
├── docker/
│   ├── app/
│   │   ├── Dockerfile.prod
│   │   └── Dockerfile.dev
├── .vscode/
│   └── launch.json
├── app/
│   └── main.py
├── requirements.txt
└── redis-data/   # optional volume mount
```