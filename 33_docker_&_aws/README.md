# Docker & AWS: From Zero to Deploying Your First App

**Module:** `33_docker_&_aws` · **Track:** AI Zero to Hero · **Stack used:** FastAPI (Python) only

> Node.js is intentionally skipped. We have not taught Node in this course yet, and **Docker and AWS do not care which language you use**. Everything you learn here works the same for Node, Next.js, or anything else. Only the Dockerfile contents change.

---

## 0. Start Here: The Big Problem

You built an AI model or an API. It works on your laptop. Now:

- Your friend runs it and gets errors. ("It works on my machine!")
- You want the world to use it, but your laptop is not on 24/7 and has no public address.
- You want to run 10 copies when traffic grows.

That is two problems:

| Problem | Solved by |
| --- | --- |
| **"It runs on my machine but breaks everywhere else"** | **Docker**: pack the app + its environment into one box that runs the same everywhere |
| **"I need a computer on the internet, always on, that anyone can reach"** | **AWS (Cloud)**: rent computers, storage, and networks from Amazon |

```mermaid
flowchart LR
    A["💻 Your laptop<br/>app works here"] -->|"Docker packs it"| B["📦 Container image<br/>app + Python + libraries"]
    B -->|"AWS runs it"| C["☁️ Cloud server<br/>always on, public"]
    C --> D["🌍 Users everywhere"]
```

### Roadmap of this module

```mermaid
flowchart TD
    S["Start"] --> P1["PART 1: Docker<br/>13 topics"]
    P1 --> P2["PART 2: AWS Beginner<br/>22 topics"]
    P2 --> P3["PART 3: Final Project<br/>FastAPI + Docker on EC2"]
    P3 --> P4["You can ship an app 🎉"]
```

### How every topic is written

1. **The problem** (why this thing exists)
2. **The idea** (simple explanation + analogy)
3. **Hands-on** (commands you can type)

---

## 1. The Demo App We Use Everywhere (FastAPI)

A tiny API with fake data. No database, no stress.

**Folder layout:**

```text
fastapi_server/
    main.py
    requirements.txt
    Dockerfile          <- we write this in Part 1
    .dockerignore
```

**`main.py`**

```python
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Dummy API Demo")

users = {
    1: {"id": 1, "name": "Ali", "role": "student"},
    2: {"id": 2, "name": "Sara", "role": "teacher"},
}
items = []   # lives in memory; resets when the app restarts


class Item(BaseModel):
    name: str
    price: float


@app.get("/")
def home():
    return {"message": "Hello from FastAPI!", "status": "running"}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/users/{user_id}")
def get_user(user_id: int):
    if user_id not in users:
        raise HTTPException(status_code=404, detail="User not found")
    return users[user_id]


@app.post("/items", status_code=201)
def create_item(item: Item):
    items.append(item.model_dump())
    return {"message": "Item created", "total_items": len(items)}


@app.get("/items")
def list_items():
    return items
```

**`requirements.txt`**

```text
fastapi
uvicorn[standard]
```

**Run it locally first** (always do this before Docker):

```bash
cd fastapi_server
python -m venv .venv
.venv\Scripts\activate          # Windows   (Mac/Linux: source .venv/bin/activate)
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

Open `http://localhost:8000/docs` in your browser to see the auto-generated test page.

**What is Uvicorn?** FastAPI defines *what* the app does. Uvicorn is the *server program* that listens for network requests and hands them to FastAPI.

---

# PART 1: DOCKER

---

## 2. Introduction to Docker

### The problem
Your app needs Python 3.12, specific library versions, and certain settings. Your friend has Python 3.9. The server has a different OS. The app breaks in confusing ways.

### The idea
**Docker** packs your app **together with its environment** into one unit that behaves the same on every computer.

**Analogy:** A shipping container. Ships and trucks do not care what is inside; they only handle the standard box. Docker does that for software.

### Three words you must know

| Word | Meaning | Analogy |
| --- | --- | --- |
| **Dockerfile** | A text file of instructions | The recipe |
| **Image** | The packaged, read-only result of the recipe | The frozen meal |
| **Container** | A running copy of an image | The meal being eaten |

```mermaid
flowchart LR
    DF["📄 Dockerfile<br/>(recipe)"] -->|docker build| IMG["📦 Image<br/>(blueprint)"]
    IMG -->|docker run| C1["▶️ Container 1"]
    IMG -->|docker run| C2["▶️ Container 2"]
    IMG -->|docker run| C3["▶️ Container 3"]
```

One image can create many containers. Changing a container does not change the image.

---

## 3. Docker Installation

### The problem
You cannot use Docker until its engine is running on your computer.

### Steps (Windows)

1. Download **Docker Desktop** from docker.com and install it.
2. Restart if asked. (Docker Desktop on Windows uses **WSL 2**; the installer will guide you.)
3. Open Docker Desktop and wait until it says **"Engine running"**.
4. Open a terminal and test:

```bash
docker --version
docker run hello-world
```

If you see a welcome message, everything works.

### What just happened?

```mermaid
sequenceDiagram
    participant You
    participant CLI as docker (client)
    participant D as Docker Daemon
    participant Hub as Docker Hub
    You->>CLI: docker run hello-world
    CLI->>D: please run this
    D->>Hub: image not found locally, download it
    Hub-->>D: hello-world image
    D->>D: create + start container
    D-->>You: prints welcome message
```

- **Client:** the `docker` command you type.
- **Daemon:** the background worker that actually does the job. If Docker Desktop is closed, commands fail with "cannot connect to the Docker daemon".

---

## 4. Docker Commands

### The problem
Docker is controlled entirely by commands. You need a small set you use every day.

### The everyday loop

```mermaid
flowchart LR
    A["Edit code"] --> B["docker build"] --> C["docker run"] --> D["docker logs"] --> E["Test"] --> A
```

### The cheat sheet

| Goal | Command |
| --- | --- |
| Download an image | `docker pull python:3.12-slim` |
| List images | `docker images` |
| Build an image | `docker build -t fastapi-demo:1.0 .` |
| Run a container | `docker run -d -p 8080:8000 --name demo fastapi-demo:1.0` |
| List running containers | `docker ps` |
| List all containers (incl. stopped) | `docker ps -a` |
| See output | `docker logs demo` |
| Follow output live | `docker logs -f demo` |
| Open a shell inside | `docker exec -it demo sh` |
| Stop | `docker stop demo` |
| Start again | `docker start demo` |
| Delete container | `docker rm demo` |
| Delete image | `docker rmi fastapi-demo:1.0` |
| Clean unused stuff | `docker system prune` |

### Flags explained

| Flag | Meaning |
| --- | --- |
| `-d` | Detached: run in background |
| `-p 8080:8000` | Map your PC's port 8080 to the container's port 8000 |
| `--name demo` | Give the container a name |
| `-e KEY=value` | Set an environment variable |
| `--rm` | Auto-delete the container when it stops |
| `-it` | Interactive terminal (for shells) |
| `-t name:tag` | (build) name and version the image |

### Container lifecycle

```mermaid
stateDiagram-v2
    [*] --> Created: docker create
    Created --> Running: docker start
    [*] --> Running: docker run
    Running --> Stopped: docker stop / crash
    Stopped --> Running: docker start
    Stopped --> Removed: docker rm
    Removed --> [*]
```

**Important rule:** a container lives **only as long as its main process lives**. If your app crashes, the container stops. That is why beginners say "my container exits immediately."

---

## 5. Docker Image Layers

### The problem
Rebuilding an image from scratch every time you change one line of code would take minutes. That would be painful.

### The idea
An image is a **stack of layers**. Almost every Dockerfile line makes one layer. Docker **caches** layers. If a line and everything above it did not change, Docker reuses the saved layer. If one layer changes, **it and every layer below it are rebuilt**.

```mermaid
flowchart TB
    L1["Layer 1: FROM python:3.12-slim<br/>(rarely changes)"] --> L2["Layer 2: COPY requirements.txt<br/>(changes sometimes)"]
    L2 --> L3["Layer 3: RUN pip install<br/>(slow! cached if layer 2 unchanged)"]
    L3 --> L4["Layer 4: COPY . .  (your code)<br/>(changes every minute)"]
    L4 --> L5["Layer 5: CMD"]
```

### The golden rule
**Put things that change rarely at the top, things that change often at the bottom.**

| ❌ Bad order | ✅ Good order |
| --- | --- |
| `COPY . .` then `pip install` | `COPY requirements.txt` → `pip install` → `COPY . .` |
| Every code edit reinstalls all packages | Code edits only redo the last copy step |

You will see the word `CACHED` in build output when a layer is reused.

---

## 6. Port Binding

### The problem
Your app listens on port 8000 *inside* the container. But the container has its own private network, so your browser cannot reach it by default.

### The idea
**Port binding (publishing)** connects a port on your computer to a port inside the container.

```mermaid
flowchart LR
    B["🌐 Browser<br/>localhost:8080"] --> H["Your PC<br/>port 8080"]
    H -->|"-p 8080:8000"| C["Container<br/>port 8000"]
    C --> U["Uvicorn + FastAPI"]
```

Format: `-p HOST_PORT:CONTAINER_PORT`

```bash
docker run -d -p 8080:8000 --name demo fastapi-demo:1.0
```

You can run two containers from the same image by using different host ports:

```bash
docker run -d -p 8081:8000 --name demo1 fastapi-demo:1.0
docker run -d -p 8082:8000 --name demo2 fastapi-demo:1.0
```

### Two beginner traps

1. **`EXPOSE 8000` does not open anything.** It is just a note. Only `-p` publishes a port.
2. **`localhost` inside a container means that container itself.** Your server must listen on `0.0.0.0` (all addresses), not `127.0.0.1`, or outside traffic cannot reach it. That is why our command has `--host 0.0.0.0`.

---

## 7. Troubleshooting Commands (Logs, etc.)

### The problem
Containers have no screen. When something breaks, you cannot "see" what happened.

### The idea
Anything your app prints is captured by Docker as **logs**. Logs are your first and best tool.

### Debug toolbox

| Command | What it tells you |
| --- | --- |
| `docker ps -a` | Is it running? Did it exit? What is the exit code? |
| `docker logs demo` | What the app printed (errors appear here) |
| `docker logs -f demo` | Live stream of output |
| `docker exec -it demo sh` | Go inside and look around (`ls`, `python --version`, `exit`) |
| `docker inspect demo` | Full details: ports, env vars, network, mounts |
| `docker stats` | Live CPU and memory use |

### Exit codes

| Code | Meaning |
| --- | --- |
| `0` | Finished cleanly |
| non-zero | Error |
| `137` | Killed (often out of memory) |

### Decision flow

```mermaid
flowchart TD
    A["Something is wrong"] --> B{"docker ps<br/>is container running?"}
    B -->|No| C["docker ps -a → see exit code<br/>docker logs → read the error<br/>Check CMD and main:app name"]
    B -->|Yes| D{"curl works?"}
    D -->|No| E["Check -p mapping<br/>Check --host 0.0.0.0<br/>Check port numbers"]
    D -->|Yes| F["It works 🎉"]
```

---

## 8. Docker vs Virtual Machines

### The problem
Before Docker, to isolate apps you used virtual machines. They work but are heavy.

### The comparison

| | Virtual Machine | Container |
| --- | --- | --- |
| Has its own full OS? | Yes | No, shares the host's kernel |
| Size | Gigabytes | Megabytes |
| Starts in | Minutes | Seconds |
| Isolation | Stronger | Good, slightly weaker |
| Best for | Different OSes, strong separation | Packaging and scaling apps |

```mermaid
flowchart TB
    subgraph VM["Virtual Machines"]
        direction TB
        H1["Hardware"] --> HY["Hypervisor"]
        HY --> G1["Guest OS 1<br/>+ App A"]
        HY --> G2["Guest OS 2<br/>+ App B"]
    end
    subgraph CT["Containers"]
        direction TB
        H2["Hardware"] --> OS["Host OS (shared kernel)"]
        OS --> DE["Docker Engine"]
        DE --> C1["App A"]
        DE --> C2["App B"]
    end
```

**Common misunderstanding:** "A container is a tiny VM." No. A container is a regular process on your computer, fenced off by the OS.

---

## 9. Developing with Docker

### The problem
Rebuilding the image after every tiny code edit is slow when you are still developing.

### The idea
During development, **mount your code folder into the container** (a *bind mount*) and let Uvicorn auto-reload. Edit on your PC, and the container sees the change instantly.

```bash
# PowerShell (Windows)
docker run -d -p 8080:8000 --name dev -v ${PWD}:/app fastapi-demo:1.0 `
  uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

```bash
# Mac / Linux
docker run -d -p 8080:8000 --name dev -v $(pwd):/app fastapi-demo:1.0 \
  uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

```mermaid
flowchart LR
    E["✏️ Edit main.py<br/>in VS Code"] --> F["Your folder"]
    F <-->|"bind mount -v"| G["/app inside container"]
    G --> U["Uvicorn --reload<br/>restarts automatically"]
    U --> B["Refresh browser: new result"]
```

| Mode | Use `--reload`? | Mount code? |
| --- | --- | --- |
| Development | Yes | Yes |
| Production | **No** | **No** (code is baked into the image) |

---

## 10. Dockerizing an Application

### The problem
Now we actually pack our FastAPI app.

### Step 1: `Dockerfile`

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 8000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

| Line | Meaning in plain English |
| --- | --- |
| `FROM python:3.12-slim` | Start from a small Linux that already has Python 3.12 |
| `WORKDIR /app` | Work inside the `/app` folder |
| `COPY requirements.txt .` | Copy only the package list first (so it can be cached) |
| `RUN pip install ...` | Install packages **at build time** |
| `COPY . .` | Now copy your code |
| `EXPOSE 8000` | Note: app uses port 8000 (documentation only) |
| `CMD [...]` | The command that runs **when the container starts** |

**`RUN` vs `CMD`:** `RUN` happens once, while building. `CMD` happens every time a container starts.

**`main:app`** means: file `main.py`, object named `app`. If the name is wrong, the container crashes at once.

### Step 2: `.dockerignore`

```text
__pycache__
*.pyc
.venv
venv
.git
.env
```

Keeps junk and secrets (like `.env`) out of the image.

### Step 3: Build, run, test

```bash
docker build -t fastapi-demo:1.0 .
docker images
docker run -d -p 8080:8000 --name demo fastapi-demo:1.0
docker ps
curl http://localhost:8080/health
```

(PowerShell: use `curl.exe`.) Or open `http://localhost:8080/docs`.

```mermaid
flowchart LR
    A["main.py<br/>requirements.txt<br/>Dockerfile"] -->|docker build| B["Image<br/>fastapi-demo:1.0"]
    B -->|"docker run -p 8080:8000"| C["Container"]
    C --> D["http://localhost:8080"]
```

### Step 4: Break it on purpose (best way to learn)

| Experiment | What you see | Lesson |
| --- | --- | --- |
| Remove `--host 0.0.0.0` from CMD | Running, but no reply | Must listen on all addresses |
| Change `main:app` to `main:application` | Container exits; `docker logs` shows the error | Container dies with its main process |
| Run with `-p 8080:9000` | Connection refused | Ports must line up |
| POST an item, `docker restart demo`, GET `/items` | List is empty | Container memory is temporary |

### Apple Silicon (M1/M2/M3) note
If you build on an ARM Mac and deploy to a normal x86 server:

```bash
docker build --platform linux/amd64 -t fastapi-demo:1.0 .
```

---

## 11. Publishing Images to Docker Hub

### The problem
Your image sits only on your laptop. Other computers (servers, teammates) cannot get it.

### The idea
A **registry** stores images online. **Docker Hub** is the most popular free one. Think of it as GitHub, but for images.

```mermaid
flowchart LR
    L["💻 Your PC<br/>docker build"] -->|docker push| R["☁️ Docker Hub<br/>yourname/fastapi-demo"]
    R -->|docker pull| S["🖥️ Any server or teammate"]
```

### Steps

1. Create a free account at hub.docker.com (remember your username).
2. Log in:

```bash
docker login
```

3. **Tag** the image with your username (the name tells Docker where to push):

```bash
docker tag fastapi-demo:1.0 YOUR_USERNAME/fastapi-demo:1.0
```

4. **Push:**

```bash
docker push YOUR_USERNAME/fastapi-demo:1.0
```

5. Anyone can now run it:

```bash
docker run -d -p 8080:8000 YOUR_USERNAME/fastapi-demo:1.0
```

**Tip:** avoid relying on the tag `latest`. It is just a label someone moves, not "the newest build." Use version numbers like `1.0`, `1.1`.

**Security:** never put passwords or API keys inside an image. A public image can be downloaded by anyone.

---

## 12. Docker Volumes

### The problem
A container's files are **temporary**. Delete the container, and everything it saved is gone. A database inside a container would lose all data. That is a disaster.

### The idea
A **volume** is storage managed by Docker that lives *outside* the container and survives deletion.

```mermaid
flowchart LR
    subgraph Container
        A["App writes<br/>to /data"]
    end
    A --> V[("Volume<br/>my-data")]
    V -.->|"survives even if<br/>container is deleted"| N["New container<br/>mounts same volume"]
```

| Storage type | Survives delete? | Use for |
| --- | --- | --- |
| Container's own files | ❌ No | Temporary stuff |
| **Named volume** | ✅ Yes | Database files, uploads |
| **Bind mount** (a folder from your PC) | ✅ Yes | Live code editing in development |

### Try it: prove data survives

```bash
docker volume create my-data

# Container 1 writes a file into the volume
docker run --rm -v my-data:/data alpine sh -c "echo 'hello volume' > /data/note.txt"

# A completely NEW container reads it
docker run --rm -v my-data:/data alpine cat /data/note.txt
# prints: hello volume
```

### Volume commands

```bash
docker volume ls
docker volume inspect my-data
docker volume rm my-data
```

**Rule:** treat containers as disposable. Anything that must persist goes in a volume or an outside service (like a database).

---

## 13. Docker Networks

### The problem
Real apps have several containers: an API, a database, maybe a cache. How do they find each other? And inside a container, `localhost` is only itself.

### The idea
Docker can create a **private network**. Containers on the same custom network reach each other **by container name**, like a phone book.

```mermaid
flowchart LR
    subgraph NET["Custom network: app-net"]
        API["api container"] -->|"call 'db:5432'"| DB["db container<br/>(name = db)"]
    end
    U["🌐 You"] -->|"published port 8000"| API
```

Only ports you **publish** (`-p`) are reachable from outside.

### Network types

| Type | Meaning |
| --- | --- |
| `bridge` | Default private network |
| `host` | Shares your PC's network directly (no isolation) |
| `none` | No networking |

### Try it

```bash
docker network create app-net

docker run -d --name db --network app-net -e POSTGRES_PASSWORD=secret postgres:16
docker run -d --name api --network app-net -p 8080:8000 fastapi-demo:1.0

# Prove 'api' can find 'db' by name:
docker exec api python -c "import socket; print(socket.gethostbyname('db'))"
```

It prints an IP address. The name `db` worked. 🎉

### Cleanup

```bash
docker rm -f api db
docker network rm app-net
```

---

## 14. Docker Compose

### The problem
Starting the API, the database, the network, and the volume with many long `docker run` commands is annoying and easy to get wrong.

### The idea
**Docker Compose** describes your whole multi-container app in one file (`docker-compose.yml`) and starts everything with one command.

**`docker-compose.yml`**

```yaml
services:
  api:
    build: .
    ports:
      - "8080:8000"
    environment:
      - DB_HOST=db
      - DB_PASSWORD=secret
    depends_on:
      - db

  db:
    image: postgres:16
    environment:
      - POSTGRES_PASSWORD=secret
    volumes:
      - pgdata:/var/lib/postgresql/data

volumes:
  pgdata:
```

```mermaid
flowchart TB
    F["docker-compose.yml"] --> N["Creates a network"]
    F --> V["Creates volume pgdata"]
    F --> A["Starts api"]
    F --> D["Starts db"]
    A <--> N
    D <--> N
    D --- V
```

### Commands

```bash
docker compose up --build     # build and start everything
docker compose up -d          # start in background
docker compose ps             # list services
docker compose logs -f        # follow all logs
docker compose down           # stop and remove containers + network
docker compose down -v        # ...and also delete volumes (data!)
```

> Our dummy app does not talk to the database yet. The goal here is to learn how Compose wires services, a network, and a volume together. The same file shape works when you add a real database later (your PostgreSQL module).

Compose also handles the `--reload` workflow from topic 9 using a `volumes: - .:/app` entry on the api service.

---

### Docker recap

```mermaid
mindmap
  root((Docker))
    Image
      Dockerfile
      Layers and cache
    Container
      run, ps, logs, exec
      Port binding
    Share
      Docker Hub push and pull
    Data
      Volumes
    Connect
      Networks
      Compose
```

---

# PART 2: AWS (BEGINNER)

---

## 15. Introduction to Cloud Computing

### The problem
To put an app online you used to buy servers, rent a room, pay for power and cooling, and wait weeks. If traffic spiked, you could not add capacity quickly. If traffic dropped, you still paid for idle machines.

### The idea
**Cloud computing** = renting computing resources (servers, storage, databases, networking) over the internet and **paying only for what you use**.

**Analogy:** Electricity. You do not build a power plant at home. You plug in and pay for the units used.

```mermaid
flowchart LR
    subgraph Old["Old way"]
        A["Buy servers"] --> B["Set up room"] --> C["Wait weeks"] --> D["Pay even when idle"]
    end
    subgraph Cloud["Cloud way"]
        E["Click / run a command"] --> F["Server ready in minutes"] --> G["Pay per use"] --> H["Delete when done"]
    end
```

### Service models

| Model | You manage | Example |
| --- | --- | --- |
| **IaaS** | The OS and everything above | EC2 (virtual machine) |
| **PaaS** | Just your code | Elastic Beanstalk |
| **SaaS** | Nothing, just use it | Gmail |

---

## 16. Introduction to AWS

### The problem
"The cloud" is just an idea. You need an actual provider.

### The idea
**AWS (Amazon Web Services)** is Amazon's cloud platform with 200+ services. You do not need them all. As a beginner, you need about 8.

```mermaid
flowchart TB
    AWS["AWS"] --> COM["Compute<br/>EC2, Lambda"]
    AWS --> STO["Storage<br/>S3, EBS"]
    AWS --> DB["Database<br/>RDS"]
    AWS --> NET["Networking<br/>VPC, Security Groups"]
    AWS --> SEC["Security<br/>IAM"]
    AWS --> MON["Monitoring<br/>CloudWatch"]
```

**Shared responsibility:** AWS secures the buildings and hardware. **You** secure how you configure things (passwords, permissions, open ports).

---

## 17. Benefits of AWS

### The problem
Why use AWS rather than your own server?

| Benefit | What it means |
| --- | --- |
| **Pay-as-you-go** | No big upfront cost |
| **Scalable** | Add or remove capacity in minutes |
| **Global** | Servers near users around the world |
| **Reliable** | Multiple data centers, built for failure |
| **Fast to start** | Server ready in minutes |
| **Secure** | Strong tools (IAM, encryption, firewalls) |
| **Huge ecosystem** | Database, AI, storage, all in one place |

---

## 18. AWS Global Infrastructure

### The problem
If your server is in the USA and your users are in Pakistan, pages load slowly. And if one data center loses power, your app dies.

### The idea
AWS is spread across the world in layers.

```mermaid
flowchart TB
    G["🌍 AWS Global"] --> R1["Region: us-east-1 (N. Virginia)"]
    G --> R2["Region: eu-west-1 (Ireland)"]
    G --> R3["Region: ap-south-1 (Mumbai)"]
    R1 --> AZ1["AZ: us-east-1a"]
    R1 --> AZ2["AZ: us-east-1b"]
    R1 --> AZ3["AZ: us-east-1c"]
    AZ1 --> DC["One or more data centers"]
```

| Term | Meaning |
| --- | --- |
| **Region** | A geographic area (e.g., `us-east-1`, `ap-south-1` Mumbai) |
| **Availability Zone (AZ)** | One or more separate data centers inside a region |
| **Edge Location** | Small sites worldwide used to deliver content fast (CloudFront) |

**Key facts**
- Most resources belong to **one region**. If you "lose" a server, check the region selector in the top-right of the console.
- Pick a region **close to your users**, and check prices (they vary).
- Spreading across **2+ AZs** keeps your app alive if one fails.

---

## 19. AWS Management Console

### The problem
You need a way to talk to AWS.

### Three ways

| Way | What it is | Good for |
| --- | --- | --- |
| **Console** | The website with buttons | Learning, exploring |
| **CLI** | Typed commands (`aws ...`) | Fast, repeatable |
| **SDK** | Code libraries (Python `boto3`) | Apps that use AWS |

### Console tour (first 10 minutes)

1. Sign in at aws.amazon.com.
2. **Top-right:** the **region** selector. Check it every time.
3. **Top-left:** the **Services** menu and the **search bar**. Type "EC2", "S3", "IAM".
4. **Top-right menu (your name):** Account, **Billing**, Security credentials.
5. Look for the **Billing dashboard** now. You will use it for cost safety.

### AWS CLI (optional now, useful later)

```bash
aws --version
aws configure          # asks: Access Key ID, Secret Key, region, output format
aws sts get-caller-identity    # "who am I acting as?"
```

---

## 20. AWS Free Tier

### The problem
Learning on a paid platform is scary. What if you get a surprise bill?

### The idea
AWS offers a **Free Tier** to experiment with, but the rules change over time, so **always read the current terms on the AWS Free Tier page when you sign up**. Typically it includes limited free usage of small EC2 instances, S3 storage, and Lambda calls, and some new accounts receive starter credits.

### Free-tier survival rules

```mermaid
flowchart TD
    A["Create account"] --> B["Set a Budget + billing alert FIRST"]
    B --> C["Use tiny resources only"]
    C --> D["Check Billing dashboard often"]
    D --> E["DELETE what you do not need"]
```

1. **Create a budget alert before launching anything.** (Billing → Budgets.)
2. Only use services/sizes marked **"Free tier eligible"**.
3. **Stop or terminate** EC2 instances when finished.
4. Remember: a few things cost money even when "idle" (e.g., Elastic IPs not attached, NAT Gateways, load balancers).
5. Finish every lab with the **cleanup** step.

---

## 21. AWS IAM (Identity and Access Management)

### The problem
Who is allowed to do what in your AWS account? If you hand out the all-powerful login to everyone (or to a script), one leak means someone can delete everything or run up a huge bill.

### The idea
**IAM** controls **who** (identity) can do **what** (permissions) on **which** resources.

**Analogy:** A building. The **root user** has the master key to every room. IAM lets you hand out limited key cards instead.

```mermaid
flowchart LR
    U["👤 User<br/>(a person)"] --> P["📜 Policy<br/>(list of allowed actions)"]
    G["👥 Group<br/>(many users)"] --> P
    R["🎭 Role<br/>(temporary identity)"] --> P
    P --> RES["Allowed on: S3, EC2, ..."]
```

| Term | Meaning |
| --- | --- |
| **Root user** | The email you signed up with. Unlimited power. **Do not use for daily work. Enable MFA.** |
| **IAM user** | An identity for a person or app |
| **Group** | A set of users sharing permissions |
| **Policy** | A JSON document listing allowed/denied actions |
| **Role** | A temporary identity that services (like EC2) or people can assume |
| **MFA** | A second login step (phone code). Always turn it on |

**Example policy** (read-only access to S3):

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": ["s3:GetObject", "s3:ListBucket"],
      "Resource": "*"
    }
  ]
}
```

**Principle of least privilege:** give only the permissions needed, nothing more.

### Do this now
1. Turn on **MFA** for the root user.
2. Create an **IAM user** (or use IAM Identity Center) with the permissions you need for learning.
3. Use that for daily work. Never share keys or paste them into GitHub.

---

## 22. Amazon EC2 (Introduction)

### The problem
Your FastAPI app needs a computer that is always on and has a public address.

### The idea
**EC2 (Elastic Compute Cloud)** = rent a **virtual server** in the cloud. You choose the OS, size, and storage. It is the "VPS" of AWS.

```mermaid
flowchart LR
    You["You"] -->|launch| EC2["🖥️ EC2 Instance<br/>Linux virtual server"]
    EC2 --> OS["Operating System (from an AMI)"]
    EC2 --> DISK["Disk (EBS)"]
    EC2 --> NETW["Network + Security Group"]
```

An EC2 **instance** is simply a virtual machine. You pay per second/hour while it runs.

---

## 23. EC2 Instance Types

### The problem
Servers come in many sizes. A tiny website and a deep-learning job need very different machines.

### The idea
An **instance type** is a combo of CPU, memory, and network. The name has a pattern:

```text
t3.micro
│ │ └── size (nano, micro, small, medium, large, xlarge ...)
│ └──── generation (newer number = newer hardware)
└────── family (what it is optimized for)
```

| Family | Optimized for | Use case |
| --- | --- | --- |
| **t** (t2, t3) | General, burstable | Learning, small apps |
| **m** | Balanced | Normal apps |
| **c** | Compute (CPU) | Heavy calculations |
| **r** | Memory (RAM) | Big in-memory data |
| **g / p** | GPU | AI and deep learning training |

For this module: a **`t`-family micro/small instance** marked **Free tier eligible**.

---

## 24. Launching an EC2 Instance

### The problem
Time to create your first server.

### Steps (Console)

```mermaid
flowchart TD
    A["EC2 → Launch instance"] --> B["Name it: fastapi-server"]
    B --> C["Choose AMI: Amazon Linux or Ubuntu"]
    C --> D["Choose instance type: free-tier eligible t-micro/t-small"]
    D --> E["Create a Key Pair → downloads .pem file"]
    E --> F["Network settings → Security Group:<br/>allow SSH 22 (your IP), HTTP/Custom TCP 8000"]
    F --> G["Storage: default 8 GB"]
    G --> H["Launch instance"]
    H --> I["Wait for: Running + 2/2 checks passed"]
```

### Notes on each choice

- **Key pair (`.pem` file):** your password-substitute for logging in. **Download it once and keep it safe.** AWS cannot give it again.
- **Security group:** the firewall. For SSH (port 22), choose **My IP**, not "anywhere."
- **Public IPv4 address:** note it from the instance details page. This is how you reach your server.

### Stop vs Terminate

| Action | Result |
| --- | --- |
| **Stop** | Pauses the instance (disk is kept, small storage cost) |
| **Terminate** | **Deletes** the instance for good |
| **Reboot** | Restarts it |

---

## 25. Connecting to EC2

### The problem
The server is running far away. How do you type commands on it?

### The idea
Use **SSH** (Secure Shell), a secure remote terminal, with your `.pem` key.

```mermaid
sequenceDiagram
    participant PC as Your PC
    participant EC2 as EC2 (public IP)
    PC->>EC2: ssh -i key.pem user@IP
    EC2-->>PC: checks your key
    EC2-->>PC: Terminal opens 🎉
```

### Windows / Mac / Linux

```bash
# Linux/Mac only: key must not be public
chmod 400 my-key.pem

ssh -i my-key.pem ec2-user@<PUBLIC_IP>     # Amazon Linux
ssh -i my-key.pem ubuntu@<PUBLIC_IP>       # Ubuntu
```

On Windows 10/11 PowerShell, `ssh` is built in. Use the full path to the `.pem` file.

### Easier alternative
In the console: select instance → **Connect** → **EC2 Instance Connect** → **Connect**. A terminal opens in your browser. No key file needed.

### Common errors

| Error | Likely cause |
| --- | --- |
| Connection timed out | Security group does not allow port 22 from your IP; wrong IP |
| Permission denied (publickey) | Wrong username, or wrong key file |
| Unprotected private key file | Fix permissions (`chmod 400`) |

---

## 26. Amazon Machine Images (AMI)

### The problem
A new server is empty. Installing the OS and software every time is slow.

### The idea
An **AMI** is a **template** used to create an EC2 instance. It holds the operating system and optionally software.

```mermaid
flowchart LR
    AMI["📀 AMI<br/>(OS + software template)"] -->|launch| I1["Instance 1"]
    AMI -->|launch| I2["Instance 2"]
    AMI -->|launch| I3["Instance 3"]
```

| Kind of AMI | Example |
| --- | --- |
| **AWS-provided** | Amazon Linux, Ubuntu, Windows |
| **Marketplace** | Pre-configured software |
| **Your own** | Snapshot of your configured server, to clone it |

**Analogy:** An AMI is a ready-made installer disc. You can also create your own AMI from a server you already set up, so new copies are ready instantly.

---

## 27. Amazon EBS (Introduction)

### The problem
A server needs a hard drive. And when you stop the server, your files should not vanish.

### The idea
**EBS (Elastic Block Store)** = a virtual **hard disk** attached to your EC2 instance. It persists independently of the instance's running state.

```mermaid
flowchart LR
    EC2["EC2 instance"] --- EBS[("EBS volume<br/>8 GB disk")]
    EBS -->|snapshot| SNAP["Backup snapshot"]
```

| Fact | Detail |
| --- | --- |
| Attached to | One EC2 instance (in the same AZ) |
| Survives **stop**? | Yes |
| Survives **terminate**? | By default the **root** volume is deleted |
| Backup | **Snapshots** |

(Not to be confused with a Docker volume. Different layer, same idea: storage that outlives the thing using it.)

---

## 28. Amazon S3 (Introduction)

### The problem
Where do you keep images, datasets, model files, and backups? An EC2 disk is tied to one server and is limited in size.

### The idea
**S3 (Simple Storage Service)** = nearly unlimited **file storage over the internet**. It is not a disk you attach; you upload and download files by name through the web or API.

**Analogy:** Google Drive or Dropbox for your apps.

```mermaid
flowchart LR
    A["Your app"] -->|upload| S3[("☁️ S3")]
    B["Your laptop"] -->|download| S3
    C["Website visitors"] -->|read public files| S3
```

| Benefit | Meaning |
| --- | --- |
| **Durable** | Extremely unlikely to lose data |
| **Scalable** | Store from 1 file to billions |
| **Cheap** | Pay per GB |
| **Versatile** | Backups, datasets, website assets, model files |

---

## 29. S3 Buckets and Objects

### The problem
How is S3 organized?

### The idea

| Term | Meaning | Analogy |
| --- | --- | --- |
| **Bucket** | A top-level container with a **globally unique name** | A drive / big folder |
| **Object** | A file + its metadata | A file |
| **Key** | The object's full name/path (`images/cat.png`) | File path |

```mermaid
flowchart TB
    B["🪣 Bucket: my-ai-datasets-2026"] --> O1["📄 data/train.csv"]
    B --> O2["📄 data/test.csv"]
    B --> O3["🖼️ images/cat.png"]
```

S3 has no real folders, only keys with slashes that *look* like folders.

### Hands-on (Console)
1. S3 → **Create bucket** → give a unique name, choose your region.
2. Keep **Block all public access = ON** (default). Safe.
3. Open bucket → **Upload** a file.
4. Click the file → see its **Object URL** (private by default).

### Hands-on (CLI)

```bash
aws s3 mb s3://my-ai-datasets-2026             # make bucket
aws s3 cp train.csv s3://my-ai-datasets-2026/data/     # upload
aws s3 ls s3://my-ai-datasets-2026/data/       # list
aws s3 cp s3://my-ai-datasets-2026/data/train.csv .    # download
aws s3 rm s3://my-ai-datasets-2026/data/train.csv      # delete
```

### Python (boto3)

```python
import boto3
s3 = boto3.client("s3")
s3.upload_file("train.csv", "my-ai-datasets-2026", "data/train.csv")
```

**Security warning:** public buckets have leaked huge amounts of private data. Keep them private unless you are intentionally hosting public files.

### S3 vs EBS

| | S3 | EBS |
| --- | --- | --- |
| Type | Object storage (files) | Block storage (a disk) |
| Attached to a server? | No, accessed over the network | Yes, one EC2 |
| Best for | Datasets, backups, media | OS and app disk |

---

## 30. AWS Regions and Availability Zones

*(We met these briefly in topic 18. Here is how they affect your decisions.)*

### The problem
"Where do I put my stuff, and how do I avoid downtime?"

### Two decisions

| Decision | Guidance |
| --- | --- |
| **Which region?** | Close to users, supports the services you need, reasonable price, any legal/data rules |
| **How many AZs?** | Use **at least 2** for anything important |

```mermaid
flowchart TB
    LB["Load Balancer"] --> A["Server in AZ-a"]
    LB --> B["Server in AZ-b"]
    A -.->|"AZ-a fails"| X["❌"]
    B --> OK["App stays up ✅"]
```

Also remember: **a resource in one region is invisible from another region** in the console. If your EC2 or bucket "disappeared," check the region selector first.

---

## 31. AWS VPC (Introduction)

### The problem
Your servers need a network. Who can see them? How do they connect to the internet? Without structure, everything is exposed.

### The idea
A **VPC (Virtual Private Cloud)** is **your own private network** inside AWS. You decide what is public and what is private.

**Analogy:** A gated housing society. The VPC is the society; subnets are streets; the gate is the Internet Gateway.

```mermaid
flowchart TB
    NET["🌐 Internet"] --> IGW["Internet Gateway"]
    IGW --> WEB
    subgraph VPC["VPC 10.0.0.0/16"]
        subgraph PUB["Public subnet"]
            WEB["EC2 web server"]
        end
        subgraph PRIV["Private subnet"]
            DBS[("Database")]
        end
        WEB --> DBS
    end
```

| Term | Meaning |
| --- | --- |
| **VPC** | Your private network |
| **Subnet** | A slice of the VPC inside one AZ |
| **Public subnet** | Has a route to the internet |
| **Private subnet** | No direct internet access (good for databases) |
| **Internet Gateway** | The VPC's door to the internet |
| **Route table** | Rules saying where traffic goes |
| **CIDR** | The IP range, e.g. `10.0.0.0/16` |

Your account comes with a **default VPC**, so EC2 works out of the box. You do not need to build one for beginner labs, but you should understand the picture.

---

## 32. Security Groups

### The problem
A server on the internet gets attacked within minutes. You must control exactly which traffic can reach it.

### The idea
A **security group** is a **virtual firewall** attached to a resource (like an EC2 instance).

- **Inbound rules:** who can connect *to* the server.
- **Outbound rules:** where the server can connect *out*. (Allowed by default.)
- **Allow rules only**, and everything not allowed is blocked.
- **Stateful:** if a request is allowed in, the reply is allowed out automatically.

```mermaid
flowchart LR
    I["🌐 Internet"] -->|"port 8000 ✅ allowed"| SG{"Security Group"}
    I -->|"port 3306 ❌ not listed"| SG
    I2["Your IP only"] -->|"port 22 SSH ✅"| SG
    SG --> EC2["EC2 instance"]
```

### Typical rules for our FastAPI server

| Type | Port | Source | Why |
| --- | --- | --- | --- |
| SSH | 22 | **My IP** | So only you can log in |
| Custom TCP | 8000 | 0.0.0.0/0 | So anyone can call the API |

**Do not** open port 22 to `0.0.0.0/0` ("anywhere"). Bots will hammer it.

### Debug rule of thumb
- **Timeout** → usually a firewall issue (security group).
- **Connection refused** → nothing is listening on that port.

---

## 33. AWS RDS (Introduction)

### The problem
Running a database yourself means installing it, patching it, backing it up, and fixing it at 3 a.m. Also, a database inside a container or on a single EC2 is risky.

### The idea
**RDS (Relational Database Service)** = a **managed database**. AWS handles installation, backups, updates, and failover. You just use it.

```mermaid
flowchart LR
    APP["FastAPI app on EC2"] -->|SQL queries| RDS[("RDS<br/>PostgreSQL / MySQL")]
    RDS --> BK["Automatic backups"]
    RDS --> HA["Optional standby in another AZ"]
```

| Fact | Detail |
| --- | --- |
| Engines | PostgreSQL, MySQL, MariaDB, Oracle, SQL Server, Aurora |
| You manage | Your tables, queries, users |
| AWS manages | Servers, patches, backups |
| Network | Put it in a **private subnet**, and allow access **only from your app's security group** |

You already learned PostgreSQL in module 13. RDS is that same database, run for you by AWS. It also solves our dummy `items` list problem: **data in a database survives restarts.**

*Beginner note:* RDS can cost money even if idle; use the free-tier option if available and **delete it** when done.

---

## 34. AWS Lambda (Introduction)

### The problem
Running a whole server 24/7 for a tiny task (resize an image, run once per hour) wastes money.

### The idea
**Lambda** runs your code **only when triggered**, with **no server to manage**. You pay only for the milliseconds your code runs.

```mermaid
flowchart LR
    T1["File uploaded to S3"] --> L["⚡ Lambda function"]
    T2["HTTP request"] --> L
    T3["Timer (every hour)"] --> L
    L --> OUT["Does the job, then stops"]
```

**Simple Python Lambda:**

```python
def lambda_handler(event, context):
    return {"statusCode": 200, "body": "Hello from Lambda!"}
```

| | EC2 | Lambda |
| --- | --- | --- |
| Runs | Always (until stopped) | Only when triggered |
| You manage | The server | Only the code |
| Pay for | Every hour it is on | Each run |
| Good for | Long-running apps | Short, event-driven tasks |

---

## 35. Amazon CloudWatch (Introduction)

### The problem
Your app is live. How do you know if it is healthy, slow, or crashing? You cannot watch it all day.

### The idea
**CloudWatch** is AWS's monitoring service.

| Feature | What it gives you |
| --- | --- |
| **Metrics** | Numbers over time (CPU %, network) |
| **Logs** | Text output from your apps |
| **Alarms** | Alerts when a number crosses a limit |
| **Dashboards** | Visual charts |

```mermaid
flowchart LR
    EC2["EC2 / App"] -->|metrics + logs| CW["📊 CloudWatch"]
    CW --> AL["⏰ Alarm: CPU > 80%"]
    AL --> N["📧 Email you (via SNS)"]
    CW --> DASH["Dashboard"]
```

### Try it
1. EC2 → select your instance → **Monitoring** tab: see CPU graphs.
2. CloudWatch → **Alarms** → create one for "CPU > 80%" or **a billing alarm** for money safety. 

Basic EC2 CPU/network metrics appear automatically. To capture memory or app logs, you install the CloudWatch agent.

---

## 36. AWS Pricing and Billing

### The problem
The scariest thing about the cloud: a surprise bill.

### How pricing works

| Pay for | Example |
| --- | --- |
| **Compute time** | EC2 per second/hour while running |
| **Storage** | S3/EBS per GB per month |
| **Data transfer** | Data leaving AWS to the internet |
| **Requests** | S3 requests, Lambda invocations |

### Where beginners get surprised

| Resource | Why it surprises |
| --- | --- |
| EC2 left running | Charges every hour |
| Elastic IP not attached | Charged when idle |
| NAT Gateway | Per hour + data (expensive) |
| Load Balancer | Per hour, even if idle |
| RDS left on | Per hour |
| Big S3 buckets / snapshots | Quietly add up |

### Cost-safety checklist

```mermaid
flowchart TD
    A["1. Create Budget + alert (day one)"] --> B["2. Use free-tier eligible sizes"]
    B --> C["3. Tag resources: project=ai-zero-to-hero"]
    C --> D["4. Check Billing dashboard weekly"]
    D --> E["5. Terminate / delete after every lab"]
```

Tools: **Billing dashboard**, **AWS Budgets**, **Cost Explorer**, **AWS Pricing Calculator** (estimate costs before building).

---

# PART 3: FINAL PROJECT: Docker + FastAPI on EC2

Now we combine everything: **Docker (Part 1) + EC2 (Part 2)**.

```mermaid
flowchart LR
    DEV["💻 Your PC<br/>build image"] -->|docker push| HUB["Docker Hub"]
    HUB -->|docker pull| EC2["☁️ EC2 server<br/>Docker installed"]
    EC2 --> C["Container: FastAPI :8000"]
    USER["🌍 User"] -->|"http://EC2_IP:8000"| C
    SG["Security Group<br/>allows 8000"] -.-> EC2
```

### Step 1: Push your image (from your PC)

```bash
docker build --platform linux/amd64 -t YOUR_USERNAME/fastapi-demo:1.0 .
docker login
docker push YOUR_USERNAME/fastapi-demo:1.0
```

### Step 2: Launch EC2
Follow topic 24. Use Amazon Linux or Ubuntu, a free-tier eligible instance, and security group rules: **SSH 22 (My IP)** and **Custom TCP 8000 (anywhere)**.

### Step 3: Connect and install Docker

```bash
ssh -i my-key.pem ec2-user@<PUBLIC_IP>

# Amazon Linux:
sudo dnf install -y docker
sudo systemctl enable --now docker
sudo usermod -aG docker ec2-user
exit            # log out and SSH back in so the group change applies
```

(On Ubuntu: `sudo apt update && sudo apt install -y docker.io`.)

### Step 4: Run your container

```bash
docker run -d -p 8000:8000 --restart unless-stopped --name api YOUR_USERNAME/fastapi-demo:1.0
docker ps
docker logs api
```

`--restart unless-stopped` brings the app back after a reboot or crash.

### Step 5: Test from your PC

```bash
curl http://<PUBLIC_IP>:8000/health
```

Or open `http://<PUBLIC_IP>:8000/docs` in a browser. **You just deployed an app to the cloud!** 🎉

### Step 6: Clean up (do not skip)

1. `docker rm -f api` (optional)
2. EC2 console → select the instance → **Instance state → Terminate**.
3. Delete any unused S3 bucket, Elastic IP, or snapshot you created.
4. Check the **Billing dashboard** to confirm nothing is still running.

---

## 37. Common Problems (Quick Table)

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| `Cannot connect to the Docker daemon` | Docker Desktop is not running | Start it |
| Container exits immediately | App crashed or wrong `main:app` | `docker logs`, fix CMD |
| Container runs but no reply | Not listening on `0.0.0.0`, or wrong `-p` | Fix host binding / ports |
| Works on laptop, not in container | Missing package in `requirements.txt` | Add it, rebuild |
| `exec format error` on the server | ARM image on x86 server | Build with `--platform linux/amd64` |
| SSH times out | Security group lacks port 22 from your IP | Edit inbound rules |
| API times out from browser | Port 8000 not open in security group | Add rule |
| API "connection refused" | Container not running / wrong port | `docker ps`, `docker logs` |
| Data lost after restart | Data kept in memory | Use a volume or a database (RDS) |
| Unexpected AWS bill | Forgotten resources | Terminate; set budgets |

---

## 38. What You Should Be Able to Do Now

**Docker**
- [ ] Explain image vs container and Docker vs VM
- [ ] Write a Dockerfile for FastAPI and explain each line
- [ ] Build, run, stop, and remove containers
- [ ] Use port binding, logs, and `exec` to debug
- [ ] Use volumes, networks, and Docker Compose
- [ ] Push an image to Docker Hub

**AWS**
- [ ] Explain cloud computing, regions, and AZs
- [ ] Navigate the AWS Console and set a billing budget
- [ ] Explain IAM (users, roles, policies, MFA)
- [ ] Launch and connect to an EC2 instance
- [ ] Store and fetch files in S3
- [ ] Explain VPC and security groups in simple words
- [ ] Recognize RDS, Lambda, and CloudWatch and know when to use each
- [ ] Deploy a Dockerized FastAPI app on EC2

---

## 39. Glossary

| Term | Meaning |
| --- | --- |
| **AMI** | Template used to launch an EC2 instance |
| **AZ** | Availability Zone: separate data center group inside a region |
| **Bind mount** | Folder from your PC mounted into a container |
| **Bucket** | S3 top-level container for objects |
| **CloudWatch** | AWS monitoring (metrics, logs, alarms) |
| **Compose** | Tool to run multi-container apps from one file |
| **Container** | Running instance of an image |
| **Docker Hub** | Public registry for images |
| **Dockerfile** | Recipe for building an image |
| **EBS** | Virtual hard disk for EC2 |
| **EC2** | Virtual servers in AWS |
| **IAM** | AWS identity and permissions system |
| **Image** | Read-only blueprint for containers |
| **Lambda** | Run code on demand without managing servers |
| **Layer** | One cached step in an image |
| **Least privilege** | Give only the permissions needed |
| **Port binding** | Connecting a host port to a container port |
| **RDS** | Managed relational database |
| **Region** | A geographic area containing AZs |
| **Registry** | Service that stores images |
| **S3** | Object storage for files |
| **Security group** | Virtual firewall for AWS resources |
| **SSH** | Secure remote terminal |
| **Subnet** | Slice of a VPC in one AZ |
| **Uvicorn** | Server program that runs FastAPI |
| **Volume** | Storage that survives container removal |
| **VPC** | Your private network inside AWS |

---

## 40. What Comes Next (Optional, Later)

- **Amazon ECR** (AWS's private image registry) instead of Docker Hub
- **Amazon ECS / Fargate** (run containers without managing servers) and **load balancers**
- **CI/CD** with GitHub Actions (auto-build and deploy on every push)
- **Infrastructure as Code** (Terraform)
- **HTTPS** with a domain (Route 53 + Certificate Manager)
- **Node.js / Next.js** deployment, once we cover Node in the course. The Docker and AWS ideas stay the same; only the Dockerfile changes.

*End of module. Now go practice: build, break, fix, deploy, and always clean up.* 🚀