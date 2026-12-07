# Developer Pulse

A small **FastAPI + PostgreSQL** app where users can publish and view developer facts. It runs with Docker Compose and was also used for an AWS EC2 deployment **learning exercise**.

> **Note:** The EC2 instance used for that exercise has been **deleted**. This project is **not currently deployed or running on AWS**.

---

## Features

- FastAPI backend
- PostgreSQL database (SQLAlchemy + Psycopg)
- HTML, CSS, and JavaScript frontend served by FastAPI
- Status endpoint that checks the API and the database connection
- Create and retrieve developer facts
- Docker Compose runs the API and the database together

## Tech stack

Python · FastAPI · Uvicorn · SQLAlchemy · Psycopg · PostgreSQL 17 · Docker · Docker Compose · Docker Hub · AWS EC2

## Architecture overview

```mermaid
flowchart LR
    B["🌐 Browser"] -->|"localhost:8000"| API["api container<br/>FastAPI + Uvicorn"]
    API -->|"db:5432 (private network)"| DB[("db container<br/>PostgreSQL")]
    DB --- V[("postgres_data volume")]
```

| Part | What it does |
| --- | --- |
| **API container** | Runs the FastAPI app: serves the frontend and the `/api/...` routes, and talks to PostgreSQL |
| **PostgreSQL container** | Stores the facts. The API creates the `developer_facts` table automatically on startup |
| **Docker Compose** | Describes both containers, their network, volume, and startup order in one file (`compose.yaml`) and starts them with one command |

## Project structure

```text
fastapi_server/
├── compose.yaml
├── main.py
├── pyproject.toml
├── README.md
└── src/
    └── fastapi_server/
        └── __init__.py
```

`main.py` serves the frontend from a `public/` folder (`public/index.html`), and `compose.yaml` uses `build: .`, which needs a `Dockerfile` in the project root. Keep both next to `main.py` and `compose.yaml`.

## Prerequisites

- Git
- Docker and Docker Compose (Docker Desktop includes both)

## Local setup

```bash
git clone <your-repository-url>
cd fastapi_server
```

Then create a `.env` file (see below).

## Environment variables

Create `.env` in the same folder as `compose.yaml`:

```env
POSTGRES_USER=developer_pulse_user
POSTGRES_PASSWORD=change_me_to_a_strong_password
POSTGRES_DB=developer_pulse
```

| Variable | Purpose |
| --- | --- |
| `POSTGRES_USER` | Database username (the Postgres container creates this user) |
| `POSTGRES_PASSWORD` | Password for that user |
| `POSTGRES_DB` | Name of the database to create |
| `DATABASE_URL` | Connection string the API uses. **You don't write it in `.env`**: `compose.yaml` builds it from the three values above: `postgresql+psycopg://USER:PASSWORD@db:5432/DB_NAME` |

If `DATABASE_URL` is not set, `main.py` falls back to a PostgreSQL on `localhost:5432`. That is only for running outside Docker.

> Never commit `.env` to GitHub (add it to `.gitignore`) and keep real credentials private.

## Running locally with Docker Compose

```bash
docker compose up -d --build
docker compose ps
curl http://localhost:8000/api/status
```

| Command | What it does and why |
| --- | --- |
| `docker compose up -d --build` | Builds the API image (`build: .`) and starts both containers in the background |
| `docker compose ps` | Shows whether the containers are running and the database is healthy |
| `curl .../api/status` | Quick test that the API is up **and** can reach PostgreSQL |

Open `http://localhost:8000` in a browser to use the frontend.

## Important Compose configuration

| Setting | Meaning |
| --- | --- |
| `build: .` | Build the API image from this project folder (local use) |
| `ports: "8000:8000"` | **Port mapping**: your computer's port 8000 → the container's port 8000, so a browser can reach the API |
| `@db:5432` in `DATABASE_URL` | Containers on the same Compose network find each other by **service name**. `db` is the Postgres service, `5432` is PostgreSQL's port |
| Why not `localhost`? | Inside a container, `localhost` means **that container itself**. The API container has no database inside it, so it must use `db` |
| `healthcheck` (`pg_isready`) | Every 5 seconds, asks Postgres "are you ready for connections?" (up to 5 retries) |
| `depends_on: condition: service_healthy` | The API starts **only after** the database passes its health check, so it doesn't start while Postgres is still booting |
| `volumes: postgres_data` | A **persistent volume**. The data survives container removal and restarts (until you delete the volume) |
| `networks: app-network` | A private bridge network shared by both containers |
| `restart: unless-stopped` | Containers restart after a crash or reboot unless you stop them |
| No `ports` on `db` | PostgreSQL (5432) is **not** published to your computer or the internet; only the API can reach it |

## API endpoints

| Method | Path | Description |
| --- | --- | --- |
| `GET` | `/` | Serves the frontend page (`public/index.html`) |
| `GET` | `/api/status` | Checks the API and the database. Returns `online` / `connected`, or **503** if the database fails |
| `GET` | `/api/facts` | Returns all facts (newest first) with a `total` count |
| `POST` | `/api/facts` | Creates a fact. Returns **201** with the saved fact |

Files in `public/` are also served under `/public`.

**Create a fact.** The body needs a `fact` of 5 to 500 characters (otherwise FastAPI returns 422):

```bash
curl -X POST http://localhost:8000/api/facts \
  -H "Content-Type: application/json" \
  -d '{"fact": "Docker Compose can start many containers with one command."}'
```

## AWS EC2 deployment learning steps

I completed this exercise once on an **Ubuntu EC2 instance**, then deleted it.

```mermaid
flowchart LR
    L["💻 Local<br/>build image"] -->|push| H["Docker Hub<br/>fdasf/developer-pulse-api:1.0"] -->|pull| E["☁️ EC2<br/>api + db containers"]
```

| # | Step | Why |
| --- | --- | --- |
| 1 | Ran and tested the app locally with Docker Compose | Make sure it works before deploying |
| 2 | Built the API image | Package the app and its dependencies into one image |
| 3 | Pushed the image to Docker Hub | A registry lets the server download the image; EC2 can't reach my laptop |
| 4 | Created an Ubuntu EC2 instance | **EC2** provides a virtual server in the cloud |
| 5 | Connected with SSH using the key pair | **SSH** is a secure remote terminal for running commands on the server |
| 6 | Installed Docker Engine and Docker Compose | The server needs them to run the containers |
| 7 | Created a deployment folder with a `.env` file | Keep configuration and secrets on the server, not in the image |
| 8 | Ran the API and PostgreSQL containers with Docker Compose | Pulls the image and starts both services |
| 9 | Added an inbound rule for **TCP port 8000** in the Security Group | See below |
| 10 | Tested the website, API, and database connection from a browser | Confirmed it worked from outside |
| 11 | **Deleted the EC2 instance** | It was only a learning exercise (avoids charges) |

**Commands used on my computer for steps 2 and 3:**

```bash
docker build -t fdasf/developer-pulse-api:1.0 .
docker login
docker push fdasf/developer-pulse-api:1.0
```

| Command | What it does and why |
| --- | --- |
| `docker build -t ... .` | Builds the API image and names it `fdasf/developer-pulse-api:1.0` |
| `docker login` | Signs in to Docker Hub so I can upload |
| `docker push ...` | Uploads the image to Docker Hub for the server to download |

**On the server (step 8):**

```bash
docker compose up -d
```

Starts both containers in the background. (Add `sudo` if your user is not in the `docker` group.)

### Local vs EC2 Compose

| | Local `compose.yaml` | EC2 deployment (exercise) |
| --- | --- | --- |
| API image | `build: .`, built from the local source | `image: fdasf/developer-pulse-api:1.0`, pulled from Docker Hub |

On EC2 the already-built image was pulled instead of building the source code on the server. I am not claiming the two Compose files were otherwise identical.

### Security Group

A **Security Group** is a firewall for the instance: only the ports you allow can be reached.

- **Inbound TCP 8000** was added so my **external browser test** could reach the API. Without it the browser times out, because the firewall blocks the traffic.
- **PostgreSQL 5432 was not opened.** The database only needs to talk to the API inside the Docker network, so exposing it would only add risk.

## Useful Docker commands

| Command | What it does |
| --- | --- |
| `docker compose logs -f api` | Follow the API's output (first place to look for errors) |
| `docker compose logs db` | Show PostgreSQL's output |
| `docker compose ps` | Container status and health |
| `docker compose exec db psql -U <POSTGRES_USER> -d <POSTGRES_DB>` | Open a database shell inside the db container |
| `docker compose config` | Check the Compose file with `.env` values filled in |
| `docker images` | List local images |

## Cleanup and stopping containers

```bash
docker compose stop        # stop containers (data stays)
docker compose down        # remove containers and network (data stays in the volume)
docker compose down -v     # also delete the PostgreSQL volume (ALL data is lost)
```

For AWS, **terminate** (not just stop) the EC2 instance, then check **EC2 → Volumes, Snapshots, Elastic IPs** and **Billing** for leftovers. The Docker Hub image stays until you delete that repository.

## Security notes

- Keep `.env` out of Git and use a strong, unique database password.
- Don't bake passwords into a Docker image.
- Never publish PostgreSQL port 5432 to the internet.
- Open only the ports you need, and allow SSH (22) only from your own IP.
- This app has **no authentication** and runs over plain **HTTP** (no HTTPS). Anyone who can reach it can add facts.
- This is a learning project, **not production-ready** (no HTTPS, backups, monitoring, or access control).