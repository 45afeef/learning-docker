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
