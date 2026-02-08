# Lesson 08 – Advanced DevContainer Features.
This lesson will focus on production-ready Dev Containers with automation, multi-container orchestration, tasks, and other advanced features that streamline real-world Python development.

**Goal**
* Take your DevContainer setup to a production-grade developer environment by introducing:
* Prebuilds for faster container startup
* Post-create commands for setup automation
* VS Code tasks for running linting, tests, or migrations
* Multi-service debugging in one container environment

We’ll continue using FastAPI + Redis, building on the previous lesson’s structure.

### Folder structure
```
08-advanced-devcontainer-features/
├── .devcontainer/
│   ├── devcontainer.json
│   ├── docker-compose.override.yml
│   └── tasks.json
├── docker/
│   ├── app/
│   │   ├── Dockerfile.prod
│   │   └── Dockerfile.dev
├── .vscode/
│   └── launch.json
├── app/
│   └── main.py
├── requirements.txt
└── redis-data/
```

### Key Features We’ll Add

1. **Prebuild**
    * Build your DevContainer before opening it to save startup time.
1. **Post-create commands**
    * Run commands automatically after the container is ready (e.g., pip install -r requirements.txt, database migrations).
1. **Tasks.json**
    * Define common tasks (linting, tests, formatting) that can be triggered from VS Code.
1. **Multi-service debugging**
    * Attach VS Code debugger to one or more services in a multi-container setup.

