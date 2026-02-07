**Philosophy**
* One folder = one concept
* Each folder is runnable in isolation
* Each step adds exactly one new idea
* Same sample app reused to reduce cognitive load
* Clear README per step

**Tech choices**
* To keep things focused on DevContainers (not language quirks):
* Language: Python (FastAPI)
* Simple
* Great debugging support
* Debugger: VS Code Python debugger
* Container base: python:3.x-slim
* Orchestrator: Docker Compose