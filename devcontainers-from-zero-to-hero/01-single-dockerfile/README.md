# Step 01 – Single Dockerfile (no DevContainer)

## What you learn
- Basic Dockerfile
- Running a web app inside a container

### Concepts
* Basic Dockerfile
* Run app in container
* No VS Code integration yet

```
01-single-dockerfile/
├── app/
│   └── main.py
├── Dockerfile
├── requirements.txt
└── README.md
```

### App example:

* Simple FastAPI “Hello World”
* Run via docker run

Goal:<br>
👉 “I understand what’s inside the container”

## Build & run
```bash
docker build -t step01 .
docker run -p 8000:8000 step01
```

### Steps to Open in a Dev Container (Dockerfile only)

1. Open VS Code
1. Open the folder 01-single-dockerfile
1. Press:
    <br>`Cmd + Shift + P` (macOS)
    <br>`Ctrl + Shift + P` (Windows/Linux)
1. Select: `Dev Containers: Open Folder in Container`
    <br>When prompted, choose: `From Dockerfile`


VS Code will:
* Build the Docker image
* Start the container
* Attach VS Code to it

☕ First build may take a minute.

### What VS Code Did Automatically

Even though you didn’t create one, VS Code internally:
* Built an image from your Dockerfile
* Mounted your source code
* Connected the editor to the container
* Installed a VS Code server inside the container
This is the magic we’ll make explicit in the next lesson.

#### Important Limitations of This Approach

This works, but it’s limited:
* No editor settings
* No extensions installed automatically
* No port forwarding
* No debugger
* No control over container lifecycle
That’s why devcontainer.json exists 👀