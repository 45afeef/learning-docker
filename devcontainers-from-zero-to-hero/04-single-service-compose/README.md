# 04 – Single Service Compose (FastAPI)

**Goal**

By the end of this lesson, the learner will:
* Run a FastAPI app inside a Dev Container
* Use docker-compose instead of a raw Dockerfile
* Expose and forward HTTP ports
* Debug FastAPI using .vscode/launch.json
* Understand how devcontainer + compose fit together
This mirrors real-world backend projects.

Folder Structure:
```
04-single-service-compose/
├── .devcontainer/
│   └── devcontainer.json
├── .vscode/
│   └── launch.json
├── docker-compose.yml
├── Dockerfile
├── app/
│   └── main.py
├── requirements.txt
└── README.md
```

