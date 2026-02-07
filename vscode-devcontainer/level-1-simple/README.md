# Level 1 - With Dockerfile

This is a python flask app that build a docker image from a Single simple Dockerfile, which also uses vscode devcontainer for debuging.

## Folder structure
``` bash
level-1-simple/
├── app.py
├── Dockerfile
└── .devcontainer/
    └── devcontainer.json
```

### 🐞 Debugging
At this level:
* Flask auto-reload
* No VS Code debugger yet
* Just open in Dev Container → run → browser

### Prerequestics
* Docker installed and running
* Vs code

## Step to proceed
1. Open the folder named "level-1-simple" in vs code
2. ReOpen the folder in container
    * Click the button `><` located at the bottom right of the vscode and Click `Reopen in container` option<br>
    or
    * Press `Ctrl+p` Then type `>reopen in container` and choose that
1. 🎊 Congratulation You have opened your firt python project in docker in vs-code devcontainer

you just opened a project inside the devcontainer, the project will not start automatically this time. You will learn how to configure auto startup of projects in comming lessons

you're good to proceed to next level