# 05 – Single Service, Multiple Ports

**Goal**
Learn how to expose multiple ports from a single containerized Python service using Docker Compose and Dev Containers.

This is common when an app has:
* a web server
* a debug port
* an admin / metrics / API port

What you’ll learn
* How to expose multiple ports in docker-compose.yml
* How Dev Containers forwards ports automatically
* How to label ports for better DX in VS Code
* How to run multiple listeners from one Python app

**Scenario**
We’ll run one Python service that exposes:
* Port 8000 → HTTP API
* Port 5678 → Debugger (debugpy)
Still one container, one service.

# Steps 

* Open the folder in new dev container
* Hit F5