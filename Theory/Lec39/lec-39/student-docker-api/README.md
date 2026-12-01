# Lecture 39: Working with Docker — Containerized Student API (FastAPI & Express)

## Project Structure
~~~text
student-docker-api/
├── README.md
├── fastapi-app/
│   ├── main.py
│   ├── requirements.txt
│   ├── Dockerfile
│   └── .dockerignore
└── express-app/
    ├── server.js
    ├── package.json
    ├── Dockerfile
    └── .dockerignore
~~~

## Installation Requirements
- Docker Desktop (Windows/macOS) or Docker Engine (Linux)
- Verify installation: `docker --version`

## Build & Run Commands
### 1. FastAPI Container (Port 8000)
~~~bash
cd fastapi-app
docker build -t student-api-fastapi:1.0 .
docker run -d --name student-fastapi -p 8000:8000 student-api-fastapi:1.0
~~~

### 2. Express Container (Port 3000)
~~~bash
cd ../express-app
docker build -t student-api-express:1.0 .
docker run -d --name student-express -p 3000:3000 student-api-express:1.0
~~~

## API Test Commands & Expected Outputs
~~~bash
curl http://localhost:8000/
# {"application":"Student API","framework":"FastAPI","status":"running"}

curl http://localhost:8000/health
# {"status":"healthy"}

curl http://localhost:8000/students
# [{"id":1,"name":"Aarav","course":"Backend Development"},{"id":2,"name":"Diya","course":"Backend Development"}]

curl http://localhost:3000/health
# {"status":"healthy"}
~~~

## Troubleshooting Example (Problem & Solution)
- **Problem:** Container runs (`docker ps` shows `Up`), and `-p 8000:8000` is mapped, but `curl http://localhost:8000/health` fails to connect.
- **Cause:** The application inside the container bound to `127.0.0.1` instead of `0.0.0.0`, blocking traffic routed from the host bridge network.
- **Solution:** Bind Uvicorn to `--host 0.0.0.0` and Express to `"0.0.0.0"`.

## Exit Questions & Answers
1. **Image vs. Container:** An **image** is a read-only package built from a `Dockerfile`; a **container** is a running instance of that image.
2. **Why bind to `0.0.0.0`?** It listens on all network interfaces inside the container so Docker port forwarding can reach the app.
3. **What does `-p 8000:8000` mean?** Maps host port `8000` (left) to container port `8000` (right).
4. **Why is `.dockerignore` useful?** Excludes `__pycache__/`, `node_modules/`, `.git/`, and `.env` from the build context to speed up builds and prevent leaking secrets.
5. **Debugging an immediately exiting container:** Run `docker ps -a` to inspect the exit code and `docker logs <container-name>` to inspect startup errors.
6. **Why keep secrets out of Docker images?** Image layers are cached and inspectable; inject secrets at runtime via environment variables (`-e` or `--env-file`).
