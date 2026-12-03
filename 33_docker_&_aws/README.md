# Docker & AWS: Containerize and Deploy Your First Project

> **Module:** `33_docker_&_aws`
> **Track:** AI Zero to Hero, Software Engineering Foundations
> **Type:** Theory and concepts (implementation happens in the labs and projects for this module)

---

## 1. Module Overview

Writing an application is only half of software engineering. The other half is **getting it to run reliably somewhere other than your laptop**, so real users can reach it.

This module teaches that second half. You will learn how to:

1. **Package** an application so it runs the same everywhere (Docker).
2. **Store** that package in a safe, remote place (Amazon ECR).
3. **Run** that package on cloud infrastructure, keep it healthy, and make it reachable (Amazon ECS).

We use one running example throughout: a **real-time collaborative editor**. Several users open the same document and see each other's changes live. This is a good example because it has a React frontend, a Node.js backend, and long-lived WebSocket connections. Real-time apps also expose deployment problems that simple apps hide.

**Definitions you need right away:**

- **Container:** A running, isolated environment that packages an application with the things it needs to run.
- **Image:** A packaged blueprint used to create containers.
- **Registry:** A place where container images are stored.
- **Deployment:** Making an application available in an environment where users can access it.
- **Orchestration:** Automatically managing containers, including starting, stopping, replacing, and scaling them.

### How this module is labeled

Each section is tagged with a level so you can see where you are on the path:

| Tag | Meaning |
|---|---|
| **[Base]** | Every beginner must understand this. |
| **[Intermediate]** | Needed to build and operate real projects. |
| **[Advanced]** | Production-grade engineering. Read it now, apply it as you grow. |

Material that goes beyond the core hands-on path is marked **Additional Engineering Knowledge**.

---

## 2. Learning Objectives

By the end of this module you will be able to:

- Explain what Docker is, why it exists, and how containers differ from virtual machines.
- Describe the difference between an image and a container, and how a Dockerfile produces an image.
- Explain ports, environment variables, networking, volumes, and the container lifecycle.
- Explain how a frontend and a backend can be served from one domain.
- Explain what a multi-stage build is and why production images should be small.
- Describe core AWS concepts: regions, Availability Zones, VPCs, subnets, security groups, and IAM.
- Explain what ECR and ECS do and how they fit together.
- Walk through a full deployment from local code to a public URL.
- Explain why real-time apps (WebSockets, shared state) need extra care when scaled.
- Diagnose common deployment failures by reasoning about causes.
- Reason about security, monitoring, cost, and cleanup.

---

## 3. Prerequisites

You should be comfortable with:

- Basic command-line use (navigating folders, running commands).
- JavaScript fundamentals and a basic idea of what Node.js is.
- A basic idea of how websites work (browser sends a request, server responds).
- Git basics.

You do **not** need prior experience with Docker, AWS, or DevOps.

**Tools you will need in the labs:**

- A computer where you can install Docker.
- An AWS account (we cover cost safety in Section 22).
- A code editor and a terminal.

---

## 4. Module Map

| Part | Section | Level |
|---|---|---|
| Understanding the application | 5-6 | Base |
| Docker fundamentals | 7-8 | Base, Intermediate |
| Single-domain routing | 9 | Intermediate |
| Dockerizing the backend | 10 | Base, Intermediate |
| Multi-stage builds | 11 | Intermediate |
| AWS fundamentals | 12 | Base, Intermediate |
| ECR | 13 | Base, Intermediate |
| ECS | 14 | Base, Intermediate |
| Deploying | 15 | Base, Intermediate |
| Real-time architecture | 16 | Intermediate, Advanced |
| Levels, decisions, failures | 17-19 | All |
| Security, observability, cost | 20-22 | Intermediate, Advanced |
| Takeaways, glossary, further learning | 23-25 | All |

---

## 5. What We Are Building

We are building a **real-time collaborative text editor**. Think of a shared document where you and a friend type at the same time and each of you sees the other's cursor and edits appear instantly.

### What the application does

- A user opens the app in a browser and joins a **room** (a shared session identified by a name or ID).
- Everyone in the same room edits one shared document.
- Every change is sent to the other users within milliseconds.
- The app shows who is currently in the room.

### Frontend and backend responsibilities

| Part | Technology | Responsibility |
|---|---|---|
| **Frontend** | React | Draws the editor and user list. Captures keystrokes. Shows updates from others. |
| **Backend** | Node.js | Accepts connections. Receives changes from one user and passes them to the others in the room. Tracks who is in each room. |

**React:** A JavaScript library for building user interfaces out of reusable components. It runs in the user's browser.

**Node.js:** A runtime that lets you run JavaScript outside the browser, for example as a server.

**Socket.io:** A library that keeps a **persistent two-way connection** open between browser and server, so either side can send messages at any time. It mostly uses WebSockets and falls back to other methods if needed.

**Yjs:** A library for **collaborative editing**. It represents a document as shared data that can be changed by many people at once, and it **merges** their changes automatically without losing anyone's edits. It uses data structures called CRDTs (Conflict-free Replicated Data Types).

**Room:** A named group of connections. Messages sent to a room are delivered only to the members of that room.

### How the pieces fit together

- **Yjs** decides *what* the document is and how edits merge.
- **Socket.io** decides *how* those edits travel between users.
- **React** shows the result.
- **Node.js** is the meeting point where updates are relayed.

---

## 6. Application Architecture

```mermaid
flowchart LR
    A["User A<br/>Browser (React + Yjs)"] <-->|"WebSocket<br/>(Socket.io)"| S["Node.js Server<br/>(Socket.io + Yjs)"]
    B["User B<br/>Browser (React + Yjs)"] <-->|"WebSocket<br/>(Socket.io)"| S
    S --- R["Room: 'project-notes'<br/>(in-memory document state)"]
```

**What to understand:** Both browsers keep a connection open to the same server. The server groups them into a room and relays document updates between them. The room's state lives in the server's memory. That detail becomes important later.

### How users exchange updates

```mermaid
sequenceDiagram
    participant A as User A (browser)
    participant S as Server
    participant B as User B (browser)
    A->>S: Join room "notes"
    B->>S: Join room "notes"
    A->>A: Types a character (Yjs creates an update)
    A->>S: Send update
    S->>B: Relay update to the room
    B->>B: Yjs applies update, editor refreshes
```

**What to understand:** A user's own browser applies the change immediately, so typing feels instant. The server only relays a small update to others. It does not need to resend the whole document.

### Why real-time apps need persistent connections

Normal web traffic follows **HTTP request/response**: the browser asks, the server answers, and the conversation is over. The server cannot speak first.

A collaborative app needs the **server to push updates** to browsers the moment someone else types. Asking the server every second ("anything new?") is slow and wasteful. A **WebSocket** solves this by opening one long-lived connection that both sides can use at any time.

```mermaid
flowchart TB
    subgraph HTTP["HTTP: ask and answer"]
        direction LR
        H1["Browser"] -->|"1. Request"| H2["Server"]
        H2 -->|"2. Response"| H1
    end
    subgraph WS["WebSocket: open line"]
        direction LR
        W1["Browser"] <-->|"Connection stays open.<br/>Either side can send anytime."| W2["Server"]
    end
```

**What to understand:** HTTP is like sending letters. WebSocket is like a phone call that stays connected.

### How frontend and backend communicate

- **Page and assets:** The browser loads the React app (HTML, JavaScript, CSS) over normal HTTP.
- **Live updates:** After loading, the React app opens a Socket.io/WebSocket connection to the backend.
- **Optional API calls:** Regular HTTP requests (for example `/api/...`) may handle things like listing rooms.

---

## 7. Docker Fundamentals [Base]

### 7.1 The problem Docker solves

Every developer has said: **"It works on my machine."**

An application depends on many things besides your code:

- The operating system and its version.
- The language runtime (for example, Node.js 20 vs Node.js 16).
- Installed libraries and system tools.
- Configuration and environment settings.

If any of these differ between your laptop, your teammate's laptop, and the production server, the app can break in confusing ways.

**Docker's idea:** Package the application *together with its environment* into one unit that behaves the same wherever it runs.

**Analogy:** A shipping container. Before standard containers, cargo was loaded loosely in different shapes, and every port handled it differently. A standard box changed everything: ships, trucks, and cranes only need to handle the box, not what is inside. Docker does this for software.

**Docker:** A platform for building, shipping, and running applications inside containers.

### 7.2 Virtual machines vs containers

Both isolate applications, but they do it differently.

**Virtual machine (VM):** A full simulated computer, including its own operating system, running on top of real hardware. It is strong isolation but heavy.

**Container:** An isolated process (or group of processes) that **shares the host's operating system kernel**. It is lighter and faster.

**Kernel:** The core of an operating system that talks to hardware and manages processes and memory.

```mermaid
flowchart TB
    subgraph VM["Virtual Machines"]
        direction TB
        V1["App A + Libraries<br/>Guest OS (full)"]
        V2["App B + Libraries<br/>Guest OS (full)"]
        VH["Hypervisor"]
        VI["Host Hardware"]
        V1 --> VH
        V2 --> VH
        VH --> VI
    end
    subgraph CT["Containers"]
        direction TB
        C1["App A + Libraries"]
        C2["App B + Libraries"]
        CE["Container Engine (Docker)"]
        CO["Host OS + Kernel"]
        CI["Host Hardware"]
        C1 --> CE
        C2 --> CE
        CE --> CO
        CO --> CI
    end
```

**What to understand:** Each VM carries a whole operating system, which costs gigabytes and minutes to start. Containers share one OS kernel, so they are measured in megabytes and start in seconds.

| | Virtual Machine | Container |
|---|---|---|
| Includes own OS | Yes | No (shares host kernel) |
| Typical size | Gigabytes | Megabytes to a few hundred MB |
| Start time | Minutes | Seconds or less |
| Isolation strength | Stronger | Good, but weaker than a VM |
| Best for | Running different OSes, strong separation | Packaging and scaling applications |

**Common misunderstanding:** "A container is a tiny VM." It is not. A container is a **regular process** on the host that is fenced off using kernel features (namespaces for isolation, cgroups for resource limits).

### 7.3 Three pictures: no container, one container, many containers

**1. Application running directly on a machine**

```mermaid
flowchart TB
    A["Your App"] --> L["Libraries and Runtime installed on the machine"]
    L --> O["Operating System"]
    O --> H["Hardware"]
```

**What to understand:** The app depends on whatever happens to be installed on the machine. Two apps needing different versions of the same library can conflict.

**2. Application running inside a container**

```mermaid
flowchart TB
    subgraph C["Container"]
        A["Your App"]
        L["Its own Runtime + Libraries"]
    end
    C --> D["Docker Engine"]
    D --> O["Host Operating System"]
    O --> H["Hardware"]
```

**What to understand:** The app brings its own dependencies inside the container. The host only needs Docker.

**3. Multiple containers on one host**

```mermaid
flowchart TB
    subgraph Host["One Host Machine"]
        direction LR
        C1["Container 1<br/>Node 20 + Backend"]
        C2["Container 2<br/>Node 16 + Old Service"]
        C3["Container 3<br/>Database"]
    end
    Host --> D["Docker Engine"]
```

**What to understand:** Containers with different, even conflicting, requirements run side by side without interfering with each other.

### 7.4 Docker architecture

**Docker Engine:** The software that builds images and runs containers. It has three parts:

- **Docker daemon (`dockerd`):** A background service that does the real work.
- **Docker client (`docker` command):** The tool you type commands into. It sends requests to the daemon.
- **Registry:** Where images are stored and downloaded from.

```mermaid
flowchart LR
    U["You<br/>docker build / run / push"] --> CL["Docker Client"]
    CL -->|"API calls"| DM["Docker Daemon"]
    DM --> IM["Local Images"]
    DM --> CN["Running Containers"]
    DM <-->|"pull / push"| RG["Registry<br/>(Docker Hub, ECR)"]
```

**What to understand:** When you type a Docker command, you are talking to a client that asks the daemon to do the work. The daemon manages images and containers and talks to registries.

### 7.5 Image vs container

**Image:** A read-only, packaged blueprint containing your app, its runtime, libraries, and settings.

**Container:** A live, running instance created from an image.

**Analogy:** An image is a **recipe (or a cake mold)**. A container is **a cake baked from it**. You can bake many cakes from one recipe. Changing one cake does not change the recipe or the other cakes.

```mermaid
flowchart LR
    I["Image<br/>(blueprint, read-only)"] -->|"docker run"| C1["Container 1"]
    I -->|"docker run"| C2["Container 2"]
    I -->|"docker run"| C3["Container 3"]
```

**What to understand:** One image can start many identical containers. The image never changes when containers run.

### 7.6 Dockerfiles and the build process

**Dockerfile:** A text file with step-by-step instructions that tell Docker how to build an image.

```mermaid
flowchart LR
    DF["Dockerfile<br/>(instructions)"] --> B["docker build"]
    SRC["Source code<br/>(build context)"] --> B
    B --> IMG["Image"]
    IMG --> RUN["docker run"]
    RUN --> CON["Container"]
```

**What to understand:** The Dockerfile says *how*, the build context provides *what*, `docker build` produces an *image*, and `docker run` turns it into a *container*.

**Build context:** The set of files and folders Docker is allowed to see and copy from while building. It is usually the folder you point `docker build` at. A bigger context means slower builds and a higher risk of copying unwanted files.

### 7.7 Image layers and caching

An image is not one big blob. It is a **stack of layers**, and almost every Dockerfile instruction creates one.

**Layer:** A saved set of file changes produced by one build step. Layers are stacked to form the final image.

```mermaid
flowchart TB
    L5["Layer 5: Start command"]
    L4["Layer 4: Copy your source code"]
    L3["Layer 3: Install dependencies"]
    L2["Layer 2: Copy package files"]
    L1["Layer 1: Base image (Node + OS)"]
    L5 --- L4 --- L3 --- L2 --- L1
```

**What to understand:** Docker caches each layer. If a step and everything before it are unchanged, Docker reuses the saved layer instead of redoing the work. If a layer changes, **that layer and every layer above it are rebuilt**.

**Why order matters:** Put things that change rarely (installing dependencies) *before* things that change often (your source code). Then editing your code does not force a slow dependency reinstall.

**Common mistake:** Copying all source code first, then installing dependencies. Every small code edit then invalidates the cache and reinstalls everything.

### 7.8 Registries and Docker Hub

**Registry:** A service that stores and distributes images.
**Repository:** A named collection of related image versions inside a registry (for example, all versions of your backend).
**Docker Hub:** The best-known public registry. Many official base images, like Node.js, come from there.

Other registries include Amazon ECR, GitHub Container Registry, and Google Artifact Registry.

### 7.9 Ports and port mapping

**Port:** A numbered "door" on a machine. A single machine can run many network services, and the port number tells traffic which service to reach (for example, `3000` or `443`).

A container has its **own isolated network**. A server listening on port 3000 *inside* a container is not automatically reachable from outside.

**Port mapping (publishing):** Connecting a port on the host to a port inside the container.

```mermaid
flowchart LR
    U["Browser"] -->|"localhost:8080"| HP["Host port 8080"]
    HP -->|"mapped to"| CP["Container port 3000"]
    CP --> APP["Node server listening on 3000"]
```

**What to understand:** The format is `host_port:container_port`. Traffic to the host's 8080 is forwarded to the container's 3000.

**Common misunderstanding:** The `EXPOSE` instruction in a Dockerfile does **not** open a port. It is documentation. Publishing happens when you run the container (or in ECS configuration).

### 7.10 Environment variables

**Environment variable:** A named setting provided to a program from outside its code (for example `PORT=3000` or `NODE_ENV=production`).

**Why use them:** The same image should run in development, testing, and production. Only the settings differ. Environment variables let you change behavior without rebuilding the image and keep secrets out of your source code.

**Common mistakes:**

- Hardcoding a port or URL in code, then being surprised when production uses different values.
- Baking secrets (passwords, API keys) into an image. Anyone with the image can extract them.
- Forgetting to provide a required variable, so the app crashes on startup.

### 7.11 Volumes and persistent data [Intermediate]

A container's file system is **temporary**. When a container is deleted, anything written inside it is gone.

**Volume:** A storage area managed outside the container's own file system that survives after the container is removed. It can be attached to containers.

| Storage type | Survives container deletion? | Typical use |
|---|---|---|
| Container's writable layer | No | Temporary files |
| Named volume | Yes | Database files, uploads |
| Bind mount (host folder) | Yes | Live code editing during development |

**What to understand:** Treat containers as **disposable**. Anything that must persist belongs in a volume or an external service (database, object storage).

### 7.12 Container lifecycle

```mermaid
stateDiagram-v2
    [*] --> Created: docker create
    Created --> Running: docker start
    Running --> Paused: docker pause
    Paused --> Running: docker unpause
    Running --> Stopped: docker stop or process exits
    Stopped --> Running: docker start
    Stopped --> Removed: docker rm
    Removed --> [*]
```

**What to understand:** A container runs **only as long as its main process runs**. If that process exits (finishes or crashes), the container stops. This explains one of the most common beginner problems: "my container exits immediately."

### 7.13 Logs and debugging basics

Containers have no screen. Anything your app prints to **standard output (stdout)** and **standard error (stderr)** is captured by Docker as **logs**.

Debugging approach:

1. Is the container running or stopped? (`docker ps`, `docker ps -a`)
2. If stopped, what was its exit code and last output? (`docker logs`)
3. If running, can you look inside? (`docker exec` to open a shell)
4. Are settings (ports, variables) what you think they are? (`docker inspect`)

**Principle:** Logs are your first and best source of truth. Write your app to log to stdout rather than to files inside the container.

### 7.14 `.dockerignore`

**`.dockerignore`:** A file listing paths Docker should leave out of the build context, similar to `.gitignore`.

Typical entries: `node_modules`, `.git`, `.env`, logs, and build output.

**Why it matters:**

- **Speed:** Smaller context uploads and builds faster.
- **Correctness:** A local `node_modules` built for your laptop's OS can overwrite the correct one inside the image.
- **Security:** Prevents `.env` files with secrets from being copied into the image.

---

## 8. Docker Networking and Communication [Intermediate]

### 8.1 How containers talk

By default, Docker creates a private virtual network on the host. Containers on the same user-defined network can reach each other **by container or service name**, and Docker provides internal DNS for this.

**DNS (Domain Name System):** The system that translates names like `example.com` into IP addresses.

```mermaid
flowchart LR
    subgraph Net["Docker network: app-net"]
        FE["frontend container"]
        BE["backend container<br/>name: backend"]
        DB["database container<br/>name: db"]
        FE -->|"http://backend:3000"| BE
        BE -->|"db:5432"| DB
    end
    USER["Your browser"] -->|"published port"| FE
```

**What to understand:** Inside the network, containers use names (`backend`, `db`) instead of IP addresses. Only ports you *publish* are reachable from outside the host.

### 8.2 Network modes (overview)

| Mode | Meaning |
|---|---|
| **bridge** (default) | Containers get a private network and talk through the host's virtual bridge. |
| **host** | Container shares the host's network directly. No isolation, no port mapping. |
| **none** | No networking at all. |

### 8.3 The `localhost` trap

**Common beginner bug:** In a container, `localhost` means **the container itself**, not your laptop and not other containers.

If the backend container tries to reach a database at `localhost:5432`, it looks *inside itself*, finds nothing, and fails. It should use the database's service name instead.

### 8.4 Docker Compose [Intermediate]

**Docker Compose:** A tool that describes a multi-container application in one file and starts everything with a single command. It is helpful when your app needs several services (frontend, backend, database, cache) working together locally.

**Why it exists:** Starting and networking several containers by hand is repetitive and error-prone. Compose records the configuration in version control so every teammate runs the same setup.

**Limit to remember:** Compose is mainly a local and small-scale tool. In AWS, ECS plays the equivalent role at production scale.

---

## 9. Frontend and Backend on the Same Domain [Intermediate]

### 9.1 Address vocabulary

**Domain:** A human-readable name for a website, such as `example.com`.
**Subdomain:** A prefix that creates a separate address under a domain, such as `api.example.com`.
**IP address:** The numeric address of a machine on a network (for example `203.0.113.10`).
**Port:** A numbered door on that machine (for example `443`).
**Hostname:** The name identifying a machine on a network. It can be a public domain or an internal name.

### 9.2 `localhost`, internal hostnames, domains, IPs, and ports compared

| Term | What it points to | Who can use it |
|---|---|---|
| `localhost` / `127.0.0.1` | "This same machine (or container)" | Only the process itself |
| Container hostname / service name | Another container on the same Docker network | Containers on that network |
| Public domain (`app.example.com`) | A public service, resolved by DNS | Anyone on the internet |
| Public IP address | A machine reachable from the internet | Anyone, if network rules allow |
| Port number | A specific service on a machine | Combined with an address |

**Analogy:** An IP address is a building's street address. The port is the apartment number. The domain is the building's name in a contact list. `localhost` is "my own apartment."

### 9.3 Why serve both from one domain?

**Decision:** Serve the frontend and backend under one domain (for example `app.example.com` and `app.example.com/api`).

**Reason:**
- **Avoids CORS problems.** Browsers restrict a page from calling a different origin unless the server explicitly allows it. Same origin means fewer headaches.
- **One public address**, one TLS certificate, and simpler URLs.
- The backend's real location stays hidden behind a single entry point.

**Alternative:** Separate domains (for example `app.example.com` and `api.example.com`), with CORS configured explicitly.

**Trade-off:** One domain needs a **routing layer** (a reverse proxy or load balancer) to decide where each request goes. Separate domains are simpler to route but require CORS setup and more certificates.

**CORS (Cross-Origin Resource Sharing):** Browser rules that decide whether a web page from one origin may call a server at another origin.
**Origin:** The combination of protocol, domain, and port.

### 9.3.1 Reverse proxy

**Reverse proxy:** A server that sits in front of your applications, receives requests from clients, and forwards each request to the right backend service.

**Analogy:** A hotel receptionist. Guests do not walk straight to rooms. They ask the front desk, which directs them.

Examples: Nginx, Caddy, and the AWS Application Load Balancer (which can route by path).

### 9.4 How routing works

```mermaid
flowchart LR
    B["Browser"] -->|"https://app.example.com/..."| P["Reverse Proxy / Load Balancer"]
    P -->|"path: /"| F["Frontend files<br/>(React build)"]
    P -->|"path: /api/*"| BE["Backend (Node.js)"]
    P -->|"path: /socket.io/*<br/>(WebSocket upgrade)"| BE
```

**What to understand:** The proxy reads each request's **path** and forwards it. Normal pages go to the frontend, API calls go to the backend, and real-time connections go to the backend's socket handler.

### 9.5 Request flow example

1. User opens `https://app.example.com/`.
2. DNS translates the domain to the proxy's address.
3. The browser connects to the proxy on port 443 (HTTPS).
4. The proxy sees path `/` and returns the React app's files.
5. The React app loads and opens a Socket.io connection to the **same domain**.
6. The proxy sees `/socket.io/...` with an upgrade request, and routes it to the backend.
7. The connection stays open. Updates flow both ways through the proxy.

### 9.6 How WebSocket routing differs

A WebSocket starts as an HTTP request that says "please upgrade this connection." The server agrees, and the same connection continues as a WebSocket.

**Why this matters for deployment:** Every component between the browser and backend (proxy, load balancer) must **support the upgrade** and **allow long idle connections**. If any piece cuts idle connections after a short timeout, users get disconnected.

---

## 10. Dockerizing the Backend [Base, Intermediate]

### 10.1 Why the backend needs a Dockerfile

The backend must run on a cloud machine we do not manually set up. A Dockerfile describes the exact recipe to prepare that environment: which Node version, which dependencies, which command starts the server. The cloud then only needs to run the resulting image.

### 10.2 How a Dockerfile reads

Docker reads instructions **top to bottom**. Each instruction produces a layer. Here is a **small illustrative example** to explain the instructions (not the lab solution):

```dockerfile
FROM node:20-alpine
WORKDIR /app
COPY package*.json ./
RUN npm ci
COPY . .
ENV PORT=3000
EXPOSE 3000
CMD ["node", "server.js"]
```

### 10.3 Instruction by instruction

| Instruction | Plain-English meaning |
|---|---|
| `FROM` | Choose the **base image** to start from. Every image builds on another. `node:20-alpine` means "Node.js 20 on a very small Linux (Alpine)." |
| `WORKDIR` | Set the **working directory** inside the image. Later instructions run from here. It is created if missing. |
| `COPY` | Copy files from your build context into the image. |
| `RUN` | Run a command **while building** (for example, install dependencies). The result is saved into a layer. |
| `ENV` | Set an **environment variable** with a default value. |
| `EXPOSE` | **Document** which port the app listens on. It does not publish it. |
| `CMD` | The default command to run **when the container starts**. |
| `ENTRYPOINT` | Fixed command for the container. `CMD` can supply default arguments to it. |
| `ARG` | A variable available **only at build time**. |
| `USER` | Switch to a non-root user for later steps and runtime. |

**Base image:** The starting point of an image, usually an OS plus a language runtime. Choosing a smaller base (like Alpine or "slim") means a smaller, usually safer image.

**`RUN` vs `CMD` (common confusion):** `RUN` happens once at **build time**. `CMD` happens each time a **container starts**.

**Why copy `package*.json` first?** So the dependency-install layer is cached and reused until dependencies actually change (see the layer caching rule in 7.7).

### 10.4 The path from code to running container

```mermaid
flowchart LR
    A["Write Dockerfile"] --> B["Build image"]
    B --> C["Run container"]
    C --> D{"Starts and stays up?"}
    D -->|"Yes"| E["Test via mapped port"]
    D -->|"No"| F["Read logs"]
    F --> G["Fix code, config, or Dockerfile"]
    G --> B
```

**What to understand:** Dockerizing is an iterative loop: build, run, observe, fix.

### 10.5 Environment variables and configuration

The backend should read its port and settings from environment variables (for example, `process.env.PORT`). Then the same image works locally and on AWS, with different values supplied at runtime.

**Decision:** Use environment variables for configuration.
**Reason:** Same image, many environments; secrets stay out of code.
**Alternative:** Config files baked into the image, or a dedicated configuration/secret service.
**Trade-off:** Variables are simple but become messy at large scale, and plain variables are not ideal for highly sensitive secrets (see Section 20).

### 10.6 Reading logs and debugging failed containers

When a container exits immediately, remember: **a container lives only as long as its main process**. Check:

1. **Logs:** Usually show the crash message (missing module, missing variable, syntax error).
2. **Exit code:** `0` means a clean finish. Non-zero means an error. `137` often means it was killed for using too much memory.
3. **Start command:** Is `CMD` pointing to the right file?
4. **Listening address:** The server must listen on `0.0.0.0` (all interfaces), not only `127.0.0.1`, or outside traffic cannot reach it.

**Teaching point:** Binding to `127.0.0.1` inside a container means "accept connections only from inside this container," which makes the port mapping useless.

---

## 11. Multi-Stage Builds [Intermediate]

### 11.1 The problem

To build a project you often need heavy tools: compilers, TypeScript, bundlers, test frameworks, dev dependencies. To **run** it you need far fewer things. If you build and run in the same image, all the build tools ship to production too.

**Build dependencies:** Things needed only to compile or prepare the app.
**Runtime dependencies:** Things the app needs while it is running.

### 11.2 The solution

**Multi-stage build:** A Dockerfile with multiple `FROM` sections (stages). An early stage builds the app. A final stage starts from a clean, small image and **copies only the finished output** from the earlier stage.

**Analogy:** A restaurant kitchen vs. the dining table. The kitchen has knives, pots, and a mess. Only the finished dish reaches the table.

```mermaid
flowchart TB
    subgraph N["Normal single-stage build"]
        direction TB
        N1["Base image"] --> N2["Install ALL dependencies<br/>(dev + build tools)"]
        N2 --> N3["Copy source"]
        N3 --> N4["Build"]
        N4 --> N5["Final image: LARGE<br/>(tools + source + output)"]
    end
    subgraph M["Multi-stage build"]
        direction TB
        M1["Stage 1: Builder<br/>install all, compile"] --> M2["Build output only"]
        M3["Stage 2: Runtime<br/>small clean base"] --> M4["Final image: SMALL<br/>(runtime deps + output)"]
        M2 -->|"COPY --from=builder"| M4
    end
```

**What to understand:** Stage 1 is thrown away after the build. Only what you deliberately copy into stage 2 ends up in the final image.

### 11.3 Why smaller images matter

- **Faster pushes and pulls:** Less data to upload to ECR and download to ECS. Faster deployments and faster recovery.
- **Lower cost:** Less storage and bandwidth.
- **Better security:** Fewer packages means a smaller **attack surface** (fewer things that can have vulnerabilities).
- **Cleaner:** No source code or compilers left in production.

### 11.4 Build cache

The same layer-caching rules apply per stage. Order instructions from least to most frequently changing. Multi-stage builds do not remove the need to think about caching; they add one more reason to be deliberate.

### 11.5 Engineering decision

**Decision:** Use multi-stage builds for production images.
**Reason:** Smaller, safer, faster-to-deploy images.
**Alternative:** Single-stage builds; or building outside Docker (for example in CI) and copying artifacts in.
**Trade-off:** Slightly more complex Dockerfile. For tiny projects the gain is small, but the habit pays off quickly.

### 11.6 Common mistakes

- Copying the **whole** builder stage instead of only the needed output.
- Forgetting runtime dependencies in the final stage (the app then crashes with "module not found").
- Using a runtime base so minimal that required system libraries are missing.
- Leaving secrets in an early stage's layers (they can still leak if that stage is ever published or cached).
- Running as `root` in the final image.

---

## 12. AWS Fundamentals [Base, Intermediate]

### 12.1 What AWS and cloud computing are

**Cloud computing:** Renting computing resources (servers, storage, networking, databases) over the internet and paying for what you use, instead of buying and maintaining your own hardware.

**AWS (Amazon Web Services):** Amazon's cloud platform, offering hundreds of services.

**Analogy:** Electricity. You do not build a power plant. You plug in and pay for usage.

**Why it exists / what it solves:** Buying servers is slow, expensive, and hard to resize. In the cloud you can create resources in minutes, scale up or down, and delete them when finished.

**Shared responsibility:** AWS secures the physical data centers and underlying systems. **You** are responsible for how you configure and use the services (permissions, network rules, your application's security).

### 12.2 Regions and Availability Zones

**Region:** A geographic area containing multiple data center groups (for example `us-east-1`, `eu-west-1`).
**Availability Zone (AZ):** One or more separate data centers inside a region, with independent power and networking. Zones in a region are connected by fast links.

```mermaid
flowchart TB
    subgraph R["Region: eu-west-1"]
        direction LR
        A1["Availability Zone A"]
        A2["Availability Zone B"]
        A3["Availability Zone C"]
    end
```

**What to understand:** Choose a region near your users (lower delay) and consider legal and pricing differences. Spread important workloads across **multiple AZs** so a failure in one data center does not take you offline.

**Common mistake:** Creating resources in one region, then not seeing them because the console is set to another region. **Most AWS resources are regional.**

### 12.3 VPC, subnets, and public vs. private networking

**VPC (Virtual Private Cloud):** Your own private, isolated network inside AWS. You control its IP range, routing, and access rules.

**Analogy:** A VPC is a fenced property. Subnets are separate buildings inside the fence.

**Subnet:** A smaller section of a VPC's address range, located in one Availability Zone.

- **Public subnet:** Has a route to the internet (via an **Internet Gateway**). Resources there *can* have public IPs.
- **Private subnet:** No direct route from the internet. Resources reach out through a **NAT Gateway** if they need internet access.

**Internet Gateway:** The VPC's door to the internet.
**NAT Gateway:** A one-way exit that lets private resources make outbound connections without being reachable from outside.
**Route table:** A set of rules deciding where network traffic goes.

```mermaid
flowchart TB
    NET["Internet"] --> IGW["Internet Gateway"]
    subgraph VPC["VPC"]
        direction TB
        subgraph PUB["Public subnet"]
            LB["Load Balancer"]
            NAT["NAT Gateway"]
        end
        subgraph PRIV["Private subnet"]
            APP["Application containers"]
        end
        IGW --> LB
        LB --> APP
        APP --> NAT
        NAT --> IGW
    end
```

**What to understand:** Public-facing entry points live in public subnets. Application servers can sit in private subnets, reachable only through the load balancer. This limits exposure.

### 12.4 Security groups

**Security group:** A virtual firewall attached to a resource that controls which network traffic may reach it (inbound) and leave it (outbound).

Key behaviors:

- **Allow rules only.** Anything not explicitly allowed inbound is blocked.
- **Stateful.** If a request is allowed in, its response is automatically allowed out.
- Rules can reference **other security groups**, for example "allow traffic to the backend only from the load balancer."

**Analogy:** A guest list at a building's door. Only listed guests (ports, sources) enter.

**Common cause of "it just times out":** A security group that does not allow the port in question.

### 12.5 IAM: identity and permissions

**IAM (Identity and Access Management):** The AWS system that decides **who** can do **what** on **which** resources.

- **User:** A person or program with long-term credentials.
- **Role:** An identity with specific permissions that can be **assumed temporarily** by a person, service, or application. Roles use short-lived credentials, which is safer than permanent keys.
- **Policy:** A document (JSON) listing allowed or denied actions on resources.

**Analogy:** A role is a **hotel keycard** programmed for specific doors. A policy is the list of doors the card opens. Services "borrow" the card only when needed.

**Principle of least privilege:** Give an identity only the permissions it needs, nothing more.

### 12.6 Compute and cloud networking basics

**Compute:** The processing power that runs your code. AWS offers several forms:

| Option | What it is | Who manages the servers |
|---|---|---|
| **EC2** | Virtual machines | You |
| **Fargate** | Run containers without managing servers | AWS |
| **Lambda** | Run short functions on demand | AWS |

**EC2 (Elastic Compute Cloud):** Rentable virtual machines.

### 12.7 Load balancers (preview)

**Load balancer:** A service that accepts incoming traffic and spreads it across multiple targets (such as containers), and sends traffic only to healthy ones.

**Target group:** The list of destinations (containers or machines) a load balancer sends traffic to, plus the health check rules for them.

**Health check:** A periodic automatic test (for example, requesting `/health`) that decides if a target is working.

**Application Load Balancer (ALB):** AWS's load balancer for HTTP/HTTPS and WebSocket traffic. It can route by path or host name.

---

## 13. Amazon ECR [Base, Intermediate]

### 13.1 What ECR is

**Amazon Elastic Container Registry (ECR):** AWS's managed service for storing Docker images privately and securely.

### 13.2 Why store images remotely?

Your image exists on your laptop after `docker build`. But AWS cannot reach your laptop, and your laptop will not be the one running production. A remote registry gives every environment a **shared, reliable place to download the exact image**.

| | Local image | Remote image (in ECR) |
|---|---|---|
| Location | Your machine | AWS registry |
| Who can use it | Only you | Authorized AWS services and people |
| Durability | Lost if the machine is lost | Stored durably |
| Used for | Development and testing | Deployment |

### 13.3 Key terms

**Repository:** A named place in ECR holding all versions of one application's image (for example, `collab-backend`).
**Tag:** A label on an image version (for example `v1.0.3`, `latest`, or a Git commit ID).
**Digest:** A unique content-based fingerprint (`sha256:...`) of an exact image. It never changes for that content.
**Image version:** One specific build, identified by its tag(s) and digest.

### 13.4 Tagging strategies [Intermediate]

| Strategy | Example | Pros | Cons |
|---|---|---|---|
| `latest` only | `app:latest` | Simple | Ambiguous: you cannot tell which code is running or roll back reliably |
| Semantic versions | `app:1.4.2` | Human-friendly | Requires discipline |
| Git commit SHA | `app:3f9c2ab` | Traceable to exact code | Not human-readable |
| Combination | `app:1.4.2` + `app:3f9c2ab` | Traceable and readable | Slightly more work |

**Decision:** Use unique, traceable tags in real deployments.
**Reason:** You can always answer "what code is running?" and can roll back to a known version.
**Alternative:** `latest`.
**Trade-off:** Unique tags need a tagging process (usually automated in CI/CD). `latest` is convenient but moves, so it makes rollbacks and debugging harder.

**Common misunderstanding:** `latest` does **not** mean "newest." It is just a tag name that someone happens to move.

### 13.5 Authentication

ECR is private. Before pushing or pulling, Docker must **prove who you are**. The usual approach: ask AWS for a **temporary login token** tied to your IAM identity, and give it to Docker. The token expires after a short time (hours), so authentication errors can appear when a session is old.

### 13.6 Push and pull flow

```mermaid
flowchart LR
    A["Local Docker Image"] -->|"1. Tag with ECR repository address"| B["Tagged image"]
    B -->|"2. Authenticate and push"| C["ECR Repository"]
    C -->|"3. Pull when a task starts"| D["ECS Deployment"]
```

**What to understand:** The image's **name includes the registry address**. Tagging with the ECR address tells Docker where `push` should send it.

**What happens on push:**

1. Docker splits the image into layers.
2. For each layer, it asks ECR whether it already has it.
3. Only **missing** layers are uploaded (this is why small, stable layers make later pushes fast).
4. ECR stores the layers and records the image manifest linking them under your tag.

**What happens on pull:** The reverse. A machine downloads the manifest and any layers it does not already have.

### 13.7 Lifecycle policies and permissions

**Lifecycle policy:** Rules that automatically delete old or untagged images (for example, "keep the last 20 images"). This controls storage cost and clutter.

**Permissions:** Controlled with IAM and repository policies. Typical separation:

- A **developer or CI system** needs permission to **push**.
- The **ECS service** needs permission to **pull** (granted via the task execution role).

Also available: **image scanning** to detect known vulnerabilities in image contents.

---

## 14. Amazon ECS [Base, Intermediate]

### 14.1 What ECS is and why orchestration exists

Running one container with `docker run` is easy. Production is harder:

- What if the container crashes at 3 a.m.?
- What if traffic doubles?
- How do you deploy a new version without downtime?
- How do you run copies across several machines?

**Orchestration** automates those jobs.

**Amazon Elastic Container Service (ECS):** AWS's managed container orchestration service. You describe *what you want running*, and ECS works continuously to make reality match.

### 14.2 Core ECS concepts

**Task definition:** A blueprint (JSON) describing how to run your container(s): which image, how much CPU and memory, ports, environment variables, logging, and roles.

**Container definition:** The part *inside* a task definition describing one specific container.

**Task:** A running instance of a task definition (one or more containers started together).

**Service:** A long-running manager that keeps a **desired number of tasks** running, replaces failed ones, and connects them to a load balancer.

**Cluster:** A logical grouping of tasks and services; the place where ECS runs your workloads.

**Desired task count:** The number of tasks you want running at all times.

**Analogy: a restaurant.**

| ECS term | Restaurant equivalent |
|---|---|
| Task definition | The **recipe card** |
| Task | One **dish being prepared** from the recipe |
| Service | The **manager** who guarantees "always have 3 dishes ready; remake any that fail" |
| Cluster | The **restaurant** (kitchen and staff) where it all happens |

```mermaid
flowchart TB
    subgraph CL["ECS Cluster"]
        direction TB
        SV["Service<br/>Desired count: 2"]
        SV --> T1["Task 1<br/>(from task definition)"]
        SV --> T2["Task 2<br/>(from task definition)"]
    end
    TD["Task Definition<br/>image, CPU, memory, ports, env, roles"] -.->|"blueprint"| T1
    TD -.->|"blueprint"| T2
```

**What to understand:** The task definition is the plan, tasks are running copies, and the service keeps the right number alive.

### 14.3 Launch types: Fargate vs EC2

**Fargate:** A serverless way to run ECS tasks. AWS provides and manages the underlying servers. You specify CPU and memory per task.

**ECS on EC2:** You run and manage a fleet of EC2 virtual machines, and ECS places containers on them.

| | Fargate | ECS on EC2 |
|---|---|---|
| Server management | None | You patch, scale, and secure instances |
| Pricing model | Per task CPU/memory/time | Per EC2 instance (use it fully for savings) |
| Flexibility | Less control of the host | Full control (GPUs, custom setups) |
| Best for | Most small to mid-size apps, simplicity | Large steady workloads, special hardware, cost tuning |

**Decision:** Use Fargate for a first deployment.
**Reason:** No servers to manage, so you focus on the app.
**Alternative:** ECS on EC2, or Kubernetes (EKS).
**Trade-off:** Fargate usually costs more per unit of compute and gives less low-level control, in exchange for less operational work.

### 14.4 CPU and memory

Each task declares CPU and memory. These are **limits and reservations**: too little and the app is slow or killed (out-of-memory); too much and you pay for unused capacity. Start modestly, observe real usage, and adjust.

### 14.5 Two different IAM roles

This is a very common confusion.

| Role | Who uses it | Purpose | Example permissions |
|---|---|---|---|
| **Task execution role** | **ECS itself**, on your behalf, to *start* the task | Pull the image from ECR, send logs to CloudWatch | `ecr:GetAuthorizationToken`, `ecr:BatchGetImage`, `logs:CreateLogStream`, `logs:PutLogEvents` |
| **Task role** | **Your application code** inside the container | Let your app call other AWS services | Read from S3, write to DynamoDB |

**Analogy:** The execution role is the **delivery driver's pass** to get the package (your container) into the building. The task role is the **employee badge** your app uses once inside.

### 14.6 Health checks and task replacement

ECS and the load balancer check that tasks are healthy.

- **Container health check:** A command run inside the container.
- **Load balancer health check:** The load balancer requests a path (such as `/health`) and expects a success response.

If a task fails checks or stops, ECS **replaces it** with a new one to maintain the desired count.

```mermaid
flowchart LR
    SV["ECS Service<br/>desired = 2"] --> OK["Task A: healthy"]
    SV --> BAD["Task B: unhealthy or crashed"]
    BAD -->|"stopped"| NEW["Task C: started as replacement"]
```

**What to understand:** You declare the goal; ECS keeps correcting reality toward it. This loop is why orchestration is powerful.

### 14.7 Service deployments

When you update a service with a new task definition revision, ECS performs a **rolling deployment** by default: it starts new tasks, waits until they are healthy, then stops old ones, so the app stays available.

### 14.8 Complete ECS architecture

```mermaid
flowchart TB
    U["Users"] --> DNS["DNS (Route 53 or other)"]
    DNS --> ALB["Application Load Balancer<br/>(public subnets)"]
    subgraph VPC["VPC"]
        subgraph Pub["Public subnets (2 AZs)"]
            ALB
        end
        subgraph Priv["Private or public subnets (2 AZs)"]
            subgraph CLU["ECS Cluster"]
                SVC["ECS Service (Fargate)"]
                SVC --> TA["Task A"]
                SVC --> TB["Task B"]
            end
        end
        ALB --> TG["Target Group (health checks)"]
        TG --> TA
        TG --> TB
    end
    ECR["Amazon ECR<br/>(image repository)"] -.->|"image pull<br/>(execution role)"| TA
    ECR -.-> TB
    TA --> CW["CloudWatch Logs"]
    TB --> CW
```

**What to understand:** Users reach the load balancer, which forwards traffic only to healthy tasks. Tasks pull their image from ECR and send logs to CloudWatch. The ECS service supervises everything.

---

## 15. Deploying the Application [Base, Intermediate]

### 15.1 The deployment pipeline at a glance

```mermaid
flowchart LR
    A["1. Build image"] --> B["2. Tag image"]
    B --> C["3. Authenticate with ECR"]
    C --> D["4. Push to ECR"]
    D --> E["5. Prepare ECS infrastructure"]
    E --> F["6. Define the task"]
    F --> G["7. Create the service"]
    G --> H["8. Configure networking"]
    H --> I["9. Configure load balancer"]
    I --> J["10. Verify"]
    J --> K["11. Test publicly"]
```

### 15.2 What happens at each stage

1. **Build the Docker image.** Docker runs your Dockerfile and creates an image on your machine. *Checkpoint:* the image runs locally.
2. **Tag the image.** You give it a name that includes the ECR repository address and a version tag. *Why:* the tag tells `docker push` where to send it.
3. **Authenticate with ECR.** Docker gets a temporary token proving it may use your private registry.
4. **Push the image.** Missing layers upload to ECR. *Checkpoint:* the image and tag appear in the ECR repository.
5. **Create or configure ECS infrastructure.** Create a cluster and ensure a VPC with subnets exists in at least two AZs.
6. **Define the ECS task.** Write the task definition: image URI, CPU/memory, container port, environment variables, log configuration, execution role (and task role if needed).
7. **Create an ECS service.** Choose desired count, launch type (Fargate), and attach to a load balancer. ECS starts tasks from your task definition.
8. **Configure networking.** Choose subnets. Configure security groups so that the **load balancer accepts public traffic** and **tasks accept traffic only from the load balancer** on the app port.
9. **Configure a load balancer (if required).** Create the ALB, a listener (for example, HTTP 80 or HTTPS 443), and a target group pointing at port 3000 (or your app's port) with a health check path. Required when you want a stable public address, health-based routing, or more than one task.
10. **Verify the deployment.** Confirm tasks are `RUNNING`, targets are `healthy`, and logs show the server started.
11. **Test the public application.** Visit the load balancer's DNS name (or your domain), load the page, and test the real-time connection from two browsers.

### 15.3 What happens inside AWS when a service starts a task

```mermaid
sequenceDiagram
    participant You
    participant ECS as ECS Service
    participant Fg as Fargate
    participant ECR
    participant TG as Target Group / ALB
    You->>ECS: Create service (task definition, count)
    ECS->>Fg: Provision capacity for a task
    Fg->>ECR: Pull image (using execution role)
    ECR-->>Fg: Image layers
    Fg->>Fg: Start container
    ECS->>TG: Register task's IP and port
    TG->>Fg: Health check (e.g. GET /health)
    Fg-->>TG: 200 OK
    TG-->>ECS: Target healthy, ready for traffic
```

**What to understand:** Many steps happen between "create service" and "users can connect." Failure at any step has a different symptom, which is the basis for debugging (Section 19).

### 15.4 How a user request reaches the deployed app

```mermaid
flowchart LR
    U["User browser"] -->|"1. Domain lookup"| D["DNS"]
    D -->|"2. Load balancer address"| U
    U -->|"3. HTTPS / WebSocket request"| ALB["Load Balancer"]
    ALB -->|"4. Security group allows"| SG["Task security group"]
    SG -->|"5. Forward to healthy target"| T["ECS Task (container: Node.js)"]
    T -->|"6. Response / live updates"| ALB
    ALB --> U
```

**What to understand:** The user never contacts the container directly. The load balancer is the single public entry point and chooses a healthy task.

### 15.5 Deployment decisions

**Decision:** Put a load balancer in front of the service.
**Reason:** Stable address, health-based routing, spreads traffic, enables HTTPS and path-based routing.
**Alternative:** Give each task a public IP and connect directly; or use API Gateway or a CDN in front.
**Trade-off:** An ALB adds hourly cost and one more component to configure, but a direct public IP changes whenever a task is replaced and offers no health-based routing.

---

## 16. Real-Time Collaboration Architecture [Intermediate, Advanced]

This section explains why a collaborative app is not "just another container."

### 16.1 Collaborative state and synchronization

**Collaborative state:** Data that several users read and change at the same time (the shared document).

**Synchronization:** Making sure everyone's copy of that state ends up the same.

Challenges:

- Two users type at the same spot simultaneously.
- Messages can arrive out of order or be delayed.
- Someone may go offline and return later.

**How Yjs helps:** Yjs represents the document so that edits **commute**: applying the same set of edits in any order gives the same final result. That is the core idea of a CRDT. Users do not need to wait for a central lock.

### 16.2 HTTP vs WebSocket in practice

| | HTTP | WebSocket |
|---|---|---|
| Connection | Short; closes after response | Long-lived; stays open |
| Who can send | Client asks, server answers | Either side, any time |
| Server memory per user | Little between requests | Holds each open connection |
| Load balancing | Each request can go to any server | A connection is tied to **one** server for its life |
| Deployment concern | Mostly stateless | Stateful: idle timeouts, reconnects, sticky behavior |

### 16.3 Two users, one server

```mermaid
flowchart LR
    A["User A"] <--> S["Backend instance<br/>Room 'notes' in memory"]
    B["User B"] <--> S
```

**What to understand:** Everything works easily. The server holds the room's state and relays updates directly between both users.

### 16.4 What happens when things go wrong

- **User disconnects:** The server removes them from the room and can notify others. Their browser should **reconnect automatically**, then resynchronize. Because Yjs merges changes, edits made offline can be merged back.
- **Backend restarts or task is replaced:** All open WebSockets are dropped. If the document lives **only in server memory**, **that state is lost** unless clients still hold it and re-send it, or it was saved elsewhere.
- **Deployments** cause the same effect: replacing a task disconnects its users.

**Teaching point:** In-memory state is fast but **disposable**, just like containers.

### 16.5 The scaling problem

Suppose you increase the ECS service to **two tasks** for reliability. The load balancer now sends User A to Task 1 and User B to Task 2.

```mermaid
flowchart TB
    A["User A"] --> LB["Load Balancer"]
    B["User B"] --> LB
    LB --> T1["Backend 1<br/>Room 'notes': only A"]
    LB --> T2["Backend 2<br/>Room 'notes': only B"]
```

**What goes wrong:** Each backend has its own separate, in-memory "notes" room. User A's updates reach only people connected to Backend 1. **A and B are in "the same room" by name but never see each other.**

**Common misunderstanding:** "More ECS tasks automatically means a scaled collaboration app." It does not. Rooms live inside each instance's memory, and instances know nothing about each other.

### 16.6 Solutions (Additional Engineering Knowledge) [Advanced]

**Option 1: Run a single task.**
- *Pros:* Simple; works.
- *Cons:* Not highly available; every deployment or crash drops all users; limited by one task's capacity.

**Option 2: Sticky sessions with room-based routing.**
- Ensure everyone in a room reaches the same instance (for example, by routing on a room identifier).
- *Pros:* Keeps design simple.
- *Cons:* Uneven load; if that instance dies, the room is lost; hard to implement well with generic load balancers.

**Option 3: A shared coordination layer (such as Redis pub/sub).**
- Backends publish room updates to a shared message system. Every backend subscribes and relays updates to its own connected users.

```mermaid
flowchart TB
    A["User A"] --> T1["Backend 1"]
    B["User B"] --> T2["Backend 2"]
    T1 <--> R["Shared coordination layer<br/>(e.g. Redis pub/sub)"]
    T2 <--> R
    R --> P["Persistent storage<br/>(database / object storage)"]
```

**What to understand:** Updates flow **through the shared layer**, so all instances see all updates in a room, wherever users are connected. A persistent store keeps the document so restarts do not erase it.

- *Pros:* Scales horizontally; tolerates instance loss.
- *Cons:* More infrastructure to run, secure, monitor, and pay for; added delay; new failure modes.

**Option 4: Purpose-built providers or servers** that handle Yjs document persistence and sync for you.

**Decision:** Add shared coordination and persistence when you need more than one backend instance or durable documents.
**Reason:** Rooms and documents stop depending on one process's memory.
**Alternative:** Stay at one instance (simple) while traffic and reliability needs are modest.
**Trade-off:** You gain resilience and scale, and lose simplicity.

### 16.7 Additional real-time deployment considerations

- **Idle timeouts:** Load balancers close connections that stay quiet too long. Use heartbeats (Socket.io pings) and configure timeouts accordingly.
- **Reconnection:** Clients must handle dropped connections gracefully.
- **Graceful shutdown:** During deployments, tasks should stop accepting new connections and let existing ones finish where possible, and clients should reconnect smoothly.
- **Transport fallbacks:** Socket.io may start with HTTP long-polling before upgrading to WebSocket. With multiple instances, polling requests from one client must hit the same instance, or you should force WebSocket-only transport.

---

## 17. Base, Intermediate, and Advanced Concepts

A summary you can use as a study checklist. Everything under the Advanced Level heading is **Additional Engineering Knowledge** that extends beyond the core hands-on path.

### Base Level

- What Docker and containers are
- Images, Dockerfiles, and layers
- Ports and port mapping
- Environment variables
- What AWS is: regions, basic services
- What ECR is and how to push an image
- ECS basics: cluster, task, service
- A basic end-to-end deployment

### Intermediate Level

- Docker networking and Docker Compose
- Volumes and persistence
- Multi-stage builds and build cache
- Image tagging strategies
- IAM roles (execution role vs task role)
- VPC, subnets, and security groups
- ECS task definitions and services
- Load balancers, target groups, and health checks
- Container logging with CloudWatch
- Basic scaling (changing desired count)

### Advanced Level (Additional Engineering Knowledge)

- Image optimization (slim bases, layer discipline, vulnerability scanning)
- Least-privilege IAM
- Private subnets with NAT or VPC endpoints
- Rolling deployments, circuit breakers, and rollback
- Auto scaling policies
- High availability across multiple AZs
- WebSocket load balancing and sticky behavior
- Shared state with Redis or equivalent
- Container security hardening
- CI/CD pipelines
- Observability: metrics, logs, traces, alarms
- Production reliability practices
- Cloud cost optimization

### Advanced topics explained

#### Rolling deployments and rollback (Additional Engineering Knowledge)

```mermaid
flowchart LR
    S0["Before:<br/>v1 v1"] --> S1["Start new:<br/>v1 v1 v2"]
    S1 --> S2["v2 healthy.<br/>Stop old:<br/>v1 v2"]
    S2 --> S3["Complete:<br/>v2 v2"]
    S1 -.->|"v2 unhealthy"| RB["Rollback to v1"]
```

**What to understand:** New tasks must pass health checks before old ones are removed, so users keep being served. If the new version fails, ECS can stop the rollout and return to the previous task definition (the **circuit breaker** feature can automate this). Unique image tags and keeping old task definition revisions make rollbacks fast.

**Rollback:** Returning to a previous known-good version after a bad release.

#### Auto scaling (Additional Engineering Knowledge)

**Auto scaling:** Automatically adding or removing tasks based on measurements like CPU use or request count.

```mermaid
flowchart LR
    M["Metric: CPU 80%"] --> P["Scaling policy"]
    P --> A["Increase desired count: 2 to 4"]
    A --> N["New tasks start"]
    M2["Metric: CPU 20%"] --> P2["Scaling policy"]
    P2 --> A2["Decrease desired count: 4 to 2"]
```

**Trade-off:** Auto scaling saves money and absorbs spikes but needs sensible limits (minimum and maximum), warm-up time, and for WebSocket apps, the shared-state design from Section 16. Scaling **in** (removing tasks) disconnects users on those tasks.

#### High availability (Additional Engineering Knowledge)

**High availability:** Designing so the system keeps working when parts fail.

Practices: run at least **two tasks across two AZs**, use a load balancer with health checks, avoid single points of failure (including your database and Redis), and test failure scenarios.

```mermaid
flowchart TB
    LB["Load Balancer"] --> T1["Task in AZ A"]
    LB --> T2["Task in AZ B"]
    T1 --> DB[("Managed datastore, multi-AZ")]
    T2 --> DB
```

#### CI/CD (Additional Engineering Knowledge)

**CI/CD (Continuous Integration / Continuous Delivery or Deployment):** Automating build, test, and release so each code change goes through the same reliable pipeline.

```mermaid
flowchart LR
    G["Push code to Git"] --> T["Run tests"]
    T --> B["Build Docker image"]
    B --> S["Scan image"]
    S --> P["Push to ECR<br/>(tag = commit SHA)"]
    P --> D["Update ECS task definition and service"]
    D --> V["Wait for healthy,<br/>roll back on failure"]
```

**What to understand:** Humans stop running commands by hand. The pipeline does the same steps every time, which reduces mistakes and makes deployments routine.

**Decision:** Automate deployment.
**Reason:** Repeatable, auditable, faster feedback.
**Alternative:** Manual console clicks or local scripts.
**Trade-off:** Setup effort and pipeline maintenance, in exchange for far fewer release errors.

---

## 18. Engineering Decisions and Trade-offs

| Decision | Reason | Alternative | Trade-off |
|---|---|---|---|
| **Containers instead of installing directly on a server** | Same environment everywhere; easy replacement and scaling | Manual install or configuration management on VMs | Need to learn Docker; slight overhead; weaker isolation than VMs |
| **Multi-stage builds** | Smaller, safer images | Single stage | A bit more Dockerfile complexity |
| **Amazon ECR** | Private, durable, integrated with IAM and ECS | Docker Hub, GitHub Container Registry | Tied to AWS; storage and data-transfer costs |
| **Amazon ECS** | Simple AWS-native orchestration | Kubernetes (EKS), plain EC2 with scripts | Less portable than Kubernetes; smaller ecosystem |
| **Fargate instead of EC2** | No server management | ECS on EC2 | Higher unit cost; less host control |
| **Load balancer** | Stable endpoint, health-aware routing, HTTPS | Direct task IPs | Extra cost and configuration |
| **Environment variables** | Same image for all environments; no secrets in code | Baked-in config; secret managers | Plain variables can leak in logs/console; use secret services for sensitive values |
| **Multiple ECS tasks** | Availability and capacity | One task | Needs stateless design or shared state; higher cost |
| **Extra architecture for real-time collaboration** | WebSocket connections and room state live in a single process's memory | Single instance | Complexity (Redis, persistence) vs. simplicity and a single point of failure |
| **One domain for frontend and backend** | No CORS issues; simple URLs | Separate domains | Needs path-based routing |

---

## 19. Failures, Limitations, and Debugging

**A debugging mindset:** Follow the request path from the outside in, and the startup path from the image outward. Ask at each point: *Did this step happen? What does the evidence say?* The same few concepts (ports, permissions, networking, configuration, state) explain most failures.

### Debugging path

```mermaid
flowchart TB
    A["Problem observed"] --> B{"Does it fail at build time, start time, or request time?"}
    B -->|"Build"| C["Check Dockerfile, build context, dependencies"]
    B -->|"Start"| D["Check logs, env vars, image pull, permissions"]
    B -->|"Request"| E["Check ports, security groups, health checks, load balancer, app logs"]
```

**What to understand:** Classify *when* it fails first. That narrows the search dramatically.

---

### 19.1 Docker build failure

1. **Observed:** `docker build` stops with an error and no image is produced.
2. **Usually means:** One instruction failed (the failing step is shown in the output).
3. **Causes:** Typo in the Dockerfile; missing file in the build context (excluded by `.dockerignore` or wrong folder); dependency install fails (network issue, incompatible version); wrong base image tag.
4. **Investigate:** Read the *first* error, not the last. Identify which step failed. Check the context path and `.dockerignore`. Try the failing command manually in a container from the previous layer.
5. **Teaches:** A build is a sequence of layers, and the build context defines what Docker can see.

### 19.2 Container exits immediately

1. **Observed:** `docker run` finishes at once; `docker ps` shows nothing; `docker ps -a` shows "Exited."
2. **Usually means:** The main process ended or crashed.
3. **Causes:** App error on startup; wrong `CMD`; missing environment variable; the process runs in the background and the foreground one finishes.
4. **Investigate:** Read logs; check exit code; run with an interactive shell to test the start command.
5. **Teaches:** A container lives exactly as long as its main process.

### 19.3 Port mismatch

1. **Observed:** Container runs, but the browser gets "connection refused" or nothing.
2. **Usually means:** Traffic is not reaching the process.
3. **Causes:** App listens on a different port than the mapping; app bound to `127.0.0.1` instead of `0.0.0.0`; no port published; ECS container port or target group port differs from the app port.
4. **Investigate:** Check logs for the actual listening port; inspect the mapping; compare the port at each layer (app, container, host/ECS, target group, security group).
5. **Teaches:** A request crosses several port boundaries and every one must line up.

### 19.4 Missing environment variables

1. **Observed:** App crashes at startup or behaves oddly ("undefined" in URLs or settings).
2. **Usually means:** The app expected a value that was not provided.
3. **Causes:** Variable set in local `.env` but not in Docker or the ECS task definition; typo in name; `.env` excluded from the image (correctly) but not supplied at runtime.
4. **Investigate:** Print (safely) which variables the app sees; compare local config to the task definition; check logs for validation errors.
5. **Teaches:** Configuration lives outside the image and must be supplied in every environment. Fail fast with clear errors on missing settings.

### 19.5 Works locally but fails in Docker

1. **Observed:** The app runs fine with `npm start` on your laptop but not in the container.
2. **Usually means:** The container's environment differs from your laptop's.
3. **Causes:** Dependencies available globally on your laptop but not declared in the project; OS-specific native modules; file path or case-sensitivity differences; missing files due to `.dockerignore`; `localhost` pointing to a different place; different Node version.
4. **Investigate:** Get a shell inside the container and run the app there; compare versions; check which files actually got copied.
5. **Teaches:** This is exactly the problem Docker reveals. It exposes hidden assumptions about your environment.

### 19.6 ECR authentication failure

1. **Observed:** `docker push` or `pull` says "no basic auth credentials" or "denied."
2. **Usually means:** Docker has no valid login for the registry.
3. **Causes:** Token expired; logged into the wrong region or account; wrong registry address; the IAM identity lacks ECR permissions; wrong AWS credentials configured locally.
4. **Investigate:** Confirm which AWS identity and region are active; confirm the registry URL; renew the login; review IAM permissions.
5. **Teaches:** ECR access depends on identity, permissions, region, and short-lived tokens.

### 19.7 Image push failure

1. **Observed:** Push fails or hangs, or the image does not appear in ECR.
2. **Usually means:** Docker could not store the image where you pointed.
3. **Causes:** Image not tagged with the repository address; repository does not exist in that region; authentication or permission problem; network interruption; very large layers.
4. **Investigate:** Check the full image name; confirm the repository exists; reauthenticate; check image size and network.
5. **Teaches:** Image names encode their destination; push is layer-by-layer, so large layers hurt.

### 19.8 ECS task fails to start

1. **Observed:** Tasks move from `PROVISIONING`/`PENDING` to `STOPPED`; service keeps retrying.
2. **Usually means:** ECS could not start or keep the container.
3. **Causes:** Image pull problem; bad task definition (invalid CPU/memory combination); container crashes immediately; missing roles; no capacity or subnet/IP issues.
4. **Investigate:** Open the stopped task and read its **stopped reason**; read container logs in CloudWatch; verify the task definition.
5. **Teaches:** ECS records why a task stopped. Reading it first saves hours.

### 19.9 ECS task cannot pull the image

1. **Observed:** Stopped reason mentions "CannotPullContainerError" or similar.
2. **Usually means:** The task could not download the image from ECR.
3. **Causes:** Execution role missing ECR permissions; wrong image URI or tag; the task is in a subnet with **no route to ECR** (no internet or NAT, and no VPC endpoints); the image was deleted by a lifecycle policy.
4. **Investigate:** Verify the exact image URI exists; check the execution role; check subnet routing and public IP settings.
5. **Teaches:** Pulling is done by ECS with the **execution role** and needs a **network path** to ECR.

### 19.10 Incorrect IAM permissions

1. **Observed:** "AccessDenied" or "not authorized to perform..." errors in the console, CLI, logs, or application.
2. **Usually means:** An identity tried an action it was not allowed to do.
3. **Causes:** Missing action in a policy; wrong resource scope; confusing execution role with task role; explicit deny; wrong account or region.
4. **Investigate:** The error names the identity and the action. Find which identity is making the call (you, ECS, or the app), then check its policies.
5. **Teaches:** Always ask "**who** is acting?" and "**what** are they allowed to do?"

### 19.11 Security group blocking traffic

1. **Observed:** Requests hang and eventually time out (not an immediate refusal).
2. **Usually means:** A firewall silently dropped the packets.
3. **Causes:** Load balancer security group does not allow inbound 80/443 from the internet; task security group does not allow the app port from the load balancer's security group; outbound rules too strict.
4. **Investigate:** Trace the path hop by hop and check the rule at each hop.
5. **Teaches:** Timeouts typically indicate firewall or routing issues; "connection refused" typically indicates nothing is listening.

### 19.12 Health check failure

1. **Observed:** Target group shows targets as `unhealthy`; ECS keeps replacing tasks.
2. **Usually means:** The load balancer's test did not get the expected response.
3. **Causes:** Health check path does not exist or returns an error; wrong port; the app takes longer to start than the grace period; security group blocks the health check; app requires authentication on the health endpoint.
4. **Investigate:** Compare configured path, port, and success codes to what the app really serves; check startup time against the **health check grace period**; read app logs.
5. **Teaches:** Health checks are a contract between your app and the platform. A bad contract creates restart loops.

### 19.13 Load balancer returns 502

1. **Observed:** Browser shows "502 Bad Gateway."
2. **Usually means:** The load balancer reached for a target but got no valid response.
3. **Causes:** The app crashed or is not listening on the expected port; target closed the connection; port mismatch; the app returned a malformed response; no healthy targets registered yet.
4. **Investigate:** Check target health; check app logs; confirm port settings; test the app directly from inside the network.
5. **Teaches:** A 502 points to the **connection between the load balancer and the app**, not the browser.

### 19.14 WebSocket connection fails

1. **Observed:** The page loads but real-time features do not work; browser console shows failed WebSocket or repeated reconnects.
2. **Usually means:** The upgrade from HTTP to WebSocket is not succeeding, or the connection is being dropped.
3. **Causes:** Proxy or load balancer path rules do not route `/socket.io/*` to the backend; using `ws://` from an HTTPS page (mixed content); idle timeout too short; CORS or origin settings; multiple instances without proper session handling for polling.
4. **Investigate:** Use the browser's network tab to see the WebSocket request and its status; check routing rules and timeouts; check server logs for connection attempts.
5. **Teaches:** Real-time traffic is long-lived, so every component in the path must support it.

### 19.15 Container restarts repeatedly

1. **Observed:** Tasks are constantly starting and stopping; running count never stabilizes.
2. **Usually means:** Something keeps killing or crashing the task.
3. **Causes:** App crash on startup; failed health checks; out-of-memory kills (exit code 137); misconfiguration; dependency (database) unreachable.
4. **Investigate:** Check stopped reasons and exit codes; read logs across several restarts; check memory metrics; temporarily relax health check to see if the app itself is stable.
5. **Teaches:** The orchestrator does its job faithfully, including endlessly restarting a broken app. The root cause is in the app or configuration.

### 19.16 Application loses in-memory state

1. **Observed:** After a deployment, crash, or scale event, documents or rooms reset or users see empty content.
2. **Usually means:** Data lived only in a process's memory.
3. **Causes:** Task replacement; restart; multiple instances with separate memory; no persistent storage.
4. **Investigate:** Confirm where state is stored; check whether tasks restarted around the time; see whether users were connected to different instances.
5. **Teaches:** Containers and tasks are **disposable**. Important state belongs in durable, shared storage (Section 16).

### Limitations to remember

- Containers share the host kernel, so isolation is weaker than a VM.
- Containers are meant to be **ephemeral**; local container storage is not durable.
- Fargate gives less host-level control than EC2.
- WebSocket scaling needs design work beyond just adding tasks.
- Cloud services bring cost and complexity; start simple, add pieces when a real need appears.

---

## 20. Security Fundamentals [Intermediate, Advanced]

Security is part of the design, not an afterthought. These are practical foundations.

### 20.1 Image and container security

- **Use minimal, trusted base images.** Fewer packages mean fewer vulnerabilities.
- **Pin versions** of base images so builds are predictable.
- **Scan images** for known vulnerabilities (ECR supports scanning).
- **Do not run as root.** Create and switch to a non-root user in the image.
- **Never bake secrets into images.** Anyone who can pull the image can read its layers.
- **Use `.dockerignore`** to avoid accidentally copying `.env` files and credentials.
- **Keep images updated.** Rebuild periodically to pick up security fixes.

### 20.2 Secrets management

**Secret:** A sensitive value such as a password, API key, or token.

Plain environment variables are fine for non-sensitive configuration. For secrets, prefer a dedicated service (AWS Secrets Manager or Systems Manager Parameter Store) that ECS can inject at runtime, with access controlled by IAM.

### 20.3 IAM least privilege

- Give each identity only the actions and resources it needs.
- Separate **execution role** and **task role**; keep each narrow.
- Avoid long-lived access keys. Prefer roles with temporary credentials.
- Never use the AWS account's **root user** for daily work. Enable multi-factor authentication (MFA).

### 20.4 Network security

- Place the load balancer in public subnets and tasks in **private subnets** when possible.
- Restrict task security groups to accept traffic **only from the load balancer's security group**.
- Use **HTTPS/TLS** for all public traffic (certificates via AWS Certificate Manager).

**TLS (Transport Layer Security):** The encryption that protects traffic between a browser and a server (the "S" in HTTPS). For WebSockets, use `wss://`.

### 20.5 Application-level security

- Validate and authenticate WebSocket connections. Anyone who can connect to a room can read and edit it unless you check who they are.
- Restrict allowed origins.
- Limit message sizes and rates to reduce abuse.

---

## 21. Monitoring and Observability [Intermediate, Advanced]

**Observability:** The ability to understand what is happening inside a running system by examining the data it produces: **logs, metrics, and traces**.

| Signal | What it is | Example in this project |
|---|---|---|
| **Logs** | Text records of events | "User joined room notes"; error stack traces |
| **Metrics** | Numbers measured over time | CPU %, memory %, request count, active WebSocket connections |
| **Traces** | The path of one request through components | Request through load balancer, backend, and database |

```mermaid
flowchart LR
    APP["ECS Tasks<br/>(stdout / stderr)"] --> CWL["CloudWatch Logs"]
    APP --> CWM["CloudWatch Metrics"]
    LBM["Load Balancer metrics"] --> CWM
    CWM --> AL["Alarms"]
    AL --> N["Notification<br/>(email / chat)"]
    CWL --> DASH["Dashboards and searches"]
    CWM --> DASH
```

**What to understand:** Tasks write to stdout; the ECS log driver sends it to CloudWatch. Metrics from tasks and the load balancer feed dashboards and alarms, so you find out about problems before users report them.

### What to watch

- Task count (running vs desired), restarts, and stopped reasons
- CPU and memory per task
- Load balancer: request counts, 4xx/5xx errors, target health, latency
- App-specific: number of active rooms and connections, reconnect rates, message throughput
- Deployment events

### Principles

- **Log to stdout** in a consistent, searchable format (structured JSON helps).
- **Set retention** on log groups so logs do not grow forever.
- **Alert on symptoms users feel** (error rate, latency, no healthy targets), not just resource numbers.
- **Never log secrets or personal data.**

---

## 22. Cost Awareness and Resource Cleanup

Cloud resources cost money **while they exist or run**, even if nobody uses them.

### Common sources of cost in this module

| Resource | Why it costs money |
|---|---|
| Fargate tasks | Billed for CPU and memory per second while running |
| Application Load Balancer | Billed per hour plus usage |
| NAT Gateway | Billed per hour plus data processed (often a surprising cost) |
| ECR storage | Billed by GB stored |
| CloudWatch Logs | Billed by ingestion and storage |
| Data transfer | Charges for some traffic leaving AWS or crossing AZs |

### Cost habits

- **Set a budget and billing alert** before creating anything.
- Use the **smallest CPU/memory** that works for learning.
- **Scale to zero** or delete services when not in use.
- Add **ECR lifecycle policies** to delete old images.
- Set **log retention**.
- Be careful with NAT gateways in learning accounts.
- Tag resources (for example, `project=ai-zero-to-hero`) so you can find and delete them later.

### Cleanup order (conceptual)

Delete things in an order that respects dependencies:

```mermaid
flowchart LR
    A["1. Set ECS service desired count to 0 / delete service"] --> B["2. Delete cluster"]
    B --> C["3. Delete load balancer and target group"]
    C --> D["4. Delete ECR images and repository"]
    D --> E["5. Delete log groups, security groups, extra network resources"]
```

**What to understand:** Remove the things that *use* others first (service), then the things they depended on (load balancer, repository, networking). Afterwards, check the billing dashboard to confirm costs stop.

**Common mistake:** Deleting the service but leaving the load balancer running, then discovering charges days later.

**Decision:** Treat cloud resources as temporary during learning.
**Reason:** Prevents surprise bills.
**Alternative:** Leave everything running "just in case."
**Trade-off:** You must re-create resources for later practice. Automating setup with infrastructure-as-code (below) makes that cheap.

**Infrastructure as Code (IaC):** Describing cloud resources in files (for example with Terraform or AWS CloudFormation/CDK) so they can be created, reviewed, and deleted repeatably.

---

## 23. Key Takeaways

1. Docker solves **environment inconsistency** by packaging an app with what it needs.
2. A container is a **process with isolation**, not a mini virtual machine.
3. An **image** is the blueprint; a **container** is a running instance. Containers are disposable.
4. **Layer order** controls build speed. Put rarely changing steps first.
5. A container only lives as long as its **main process**. Logs explain most early failures.
6. In containers, **`localhost` means "this container."** Use service names and the right bind address (`0.0.0.0`).
7. **Multi-stage builds** ship only what runs, producing smaller, safer, faster images.
8. **Never put secrets in images.** Supply configuration at runtime and use secret services for sensitive values.
9. AWS organizes the world into **regions, Availability Zones, VPCs, and subnets**, with **security groups** and **IAM** controlling access.
10. **ECR** stores images; **ECS** runs them. The task definition is the blueprint, the task is a running copy, and the service keeps the desired number alive.
11. The **execution role** gets the container started; the **task role** is for your app's own AWS calls.
12. A **load balancer** gives a stable public entry point and sends traffic only to healthy targets.
13. Real-time apps hold **state in memory** and keep **long-lived connections**. **More tasks does not automatically mean a working scaled collaboration app**; you need shared coordination and persistence.
14. Debug by locating **when** it fails (build, start, request) and following the path hop by hop.
15. Security, observability, and cost are part of engineering from the start.
16. Automate releases with **CI/CD** and always **clean up** unused resources.

---

## 24. Docker & AWS Glossary

**Alpine:** A very small Linux distribution often used as a base image to keep images small.

**Application Load Balancer (ALB):** An AWS load balancer for HTTP, HTTPS, and WebSocket traffic that can route requests by path or host name.

**Auto scaling:** Automatically increasing or decreasing the number of running tasks based on measurements like CPU use or request count.

**Availability Zone (AZ):** One or more separate data centers within an AWS region, with independent power and networking.

**AWS (Amazon Web Services):** Amazon's cloud platform that rents computing, storage, networking, and many other services.

**Base image:** The starting image a Dockerfile builds on, such as an OS plus a language runtime.

**Bind mount:** A folder from the host machine made available inside a container, often used for development.

**Bridge network:** Docker's default private network that lets containers on one host talk to each other.

**Build context:** The files and folders Docker can access and copy from while building an image.

**Build stage:** One `FROM` section in a multi-stage Dockerfile, often used to compile or prepare the app.

**Cache (build cache):** Saved image layers that Docker reuses when a build step has not changed.

**CI/CD:** Automation that builds, tests, and releases code changes through a repeatable pipeline.

**Cloud computing:** Renting computing resources over the internet and paying for what you use.

**Cluster (ECS):** A logical group in ECS where your tasks and services run.

**CloudWatch:** AWS's service for collecting logs, metrics, and alarms.

**Collaborative state:** Data that multiple users read and change at the same time, such as a shared document.

**Container:** A running, isolated environment that packages an application with the things it needs to run.

**Container definition:** The part of an ECS task definition that describes one container (image, ports, variables, and so on).

**CORS:** Browser rules that decide whether a web page from one origin may call a server on a different origin.

**CRDT:** A data structure that lets many users edit shared data independently and merge changes automatically without conflicts.

**Desired count:** The number of tasks an ECS service tries to keep running.

**Digest:** A unique fingerprint of an exact image's content that never changes.

**DNS:** The system that translates domain names into IP addresses.

**Docker:** A platform for building, shipping, and running applications in containers.

**Docker Compose:** A tool for defining and running multiple containers together from one configuration file.

**Docker daemon:** The background service of Docker Engine that builds images and runs containers.

**Docker Engine:** The core Docker software that builds images and runs containers.

**Docker Hub:** A well-known public registry for container images.

**Dockerfile:** A text file with instructions telling Docker how to build an image.

**`.dockerignore`:** A file listing what Docker should leave out of the build context.

**Domain:** A human-readable name for a website, such as `example.com`.

**EC2 (Elastic Compute Cloud):** AWS virtual machines you can rent and manage.

**ECR (Elastic Container Registry):** AWS's private service for storing container images.

**ECS (Elastic Container Service):** AWS's service for running and managing containers.

**Environment variable:** A named setting given to a program from outside its code.

**Exit code:** A number a process returns when it ends; `0` means success, non-zero means an error.

**Fargate:** An ECS option that runs containers without you managing servers.

**Health check:** An automatic periodic test to decide whether an application or container is working.

**High availability:** A design that keeps a system working even when some parts fail.

**HTTP:** The request-and-response protocol used by the web.

**HTTPS:** HTTP encrypted with TLS.

**IAM (Identity and Access Management):** The AWS system controlling who can do what on which resources.

**Image:** A packaged blueprint used to create containers.

**Infrastructure as Code (IaC):** Describing cloud resources in files so they can be created and deleted repeatably.

**Internet Gateway:** The component that connects a VPC to the internet.

**IP address:** The numeric address of a machine on a network.

**Kernel:** The core of an operating system that manages hardware, memory, and processes.

**Layer:** A saved set of file changes from one build step; layers stack to form an image.

**Least privilege:** Giving an identity only the permissions it needs and nothing more.

**Lifecycle policy:** Rules that automatically delete old or unused images in a repository.

**Load balancer:** A service that spreads incoming traffic across multiple targets and avoids unhealthy ones.

**Logs:** Text records of events produced by an application or system.

**Metrics:** Numbers measured over time, such as CPU use or request counts.

**Multi-stage build:** A Dockerfile technique that builds in one stage and copies only the needed output into a smaller final image.

**NAT Gateway:** A component that lets private resources make outbound internet connections without being reachable from outside.

**Node.js:** A runtime that lets JavaScript run outside the browser, such as on a server.

**Observability:** The ability to understand a running system through its logs, metrics, and traces.

**Orchestration:** Automatically managing containers, including starting, stopping, replacing, and scaling them.

**Origin:** The combination of protocol, domain, and port that identifies where a web page or request comes from.

**Policy (IAM):** A document that lists allowed or denied actions on resources.

**Port:** A numbered door on a machine that directs network traffic to a specific service.

**Port mapping:** Connecting a port on the host to a port inside a container.

**Private subnet:** A subnet with no direct route from the internet.

**Public subnet:** A subnet with a route to the internet.

**Pub/sub (publish/subscribe):** A messaging pattern where publishers send messages to a channel and all subscribers receive them.

**React:** A JavaScript library for building user interfaces from reusable components.

**Redis:** A fast in-memory data store often used for caching and for sharing messages or state between servers.

**Region:** A geographic area where AWS has data centers.

**Registry:** A place where container images are stored.

**Repository:** A named collection of versions of one image inside a registry.

**Reverse proxy:** A server that receives requests and forwards them to the correct backend service.

**Role (IAM):** An identity with specific permissions that can be temporarily assumed by a service or person.

**Rolling deployment:** Replacing old versions with new ones gradually so the app stays available.

**Rollback:** Returning to a previous known-good version after a bad release.

**Room:** A named group of connections that receive the same messages.

**Route table:** A set of rules that decides where network traffic goes.

**Scaling:** Changing how much capacity (such as number of tasks) is running.

**Secret:** A sensitive value such as a password or API key.

**Security group:** A virtual firewall that controls which network traffic may reach or leave a resource.

**Service (ECS):** An ECS component that keeps a desired number of tasks running and replaces failed ones.

**Socket.io:** A library that keeps a persistent two-way connection between browser and server.

**Sticky sessions:** A load balancer setting that sends a client's requests to the same target each time.

**Subdomain:** A prefix creating a separate address under a domain, such as `api.example.com`.

**Subnet:** A smaller section of a VPC's network located in one Availability Zone.

**Synchronization:** Making sure all users' copies of shared data end up the same.

**Tag (image):** A label on an image version, such as `v1.0.3`.

**Target group:** The list of destinations a load balancer sends traffic to, along with their health check rules.

**Task (ECS):** A running instance of a task definition.

**Task definition:** A blueprint describing how ECS should run one or more containers.

**Task execution role:** The role ECS uses to start a task, such as pulling its image and sending logs.

**Task role:** The role a running application uses to call other AWS services.

**TLS:** The encryption technology that secures traffic between a browser and server.

**Traces:** Records of the path a single request takes through different components.

**Virtual machine (VM):** A full simulated computer with its own operating system running on real hardware.

**Volume:** Storage managed outside a container's own file system that survives after the container is removed.

**VPC (Virtual Private Cloud):** Your own private, isolated network inside AWS.

**WebSocket:** A long-lived two-way connection between browser and server where either side can send data at any time.

**Yjs:** A library for collaborative editing that merges simultaneous changes from many users automatically.

---

## 25. Further Learning

**Official documentation**

- Docker documentation: guides on Dockerfile best practices, multi-stage builds, networking, and Compose.
- Amazon ECR User Guide.
- Amazon ECS Developer Guide (task definitions, services, deployments, Fargate).
- AWS VPC and IAM documentation.
- Socket.io documentation: especially the sections on deployment with multiple servers and the Redis adapter.
- Yjs documentation: providers, persistence, and awareness (presence of users).

**Concepts to explore next**

- Infrastructure as Code with Terraform or AWS CDK.
- CI/CD with GitHub Actions deploying to ECS.
- AWS Secrets Manager and Systems Manager Parameter Store.
- Amazon Route 53 and AWS Certificate Manager for custom domains and HTTPS.
- Amazon CloudFront as a CDN in front of the frontend.
- Managed Redis (Amazon ElastiCache) and databases (Amazon RDS, DynamoDB).
- Kubernetes and Amazon EKS as an alternative orchestrator.
- The AWS Well-Architected Framework (security, reliability, cost, performance, operations).
- Container security tooling: image scanning, runtime security, software bills of materials (SBOM).

**Suggested path after this module**

1. Complete the Docker and AWS labs for this module.
2. Add automated deployment with CI/CD.
3. Add persistence for documents and shared coordination for multiple instances.
4. Add monitoring dashboards and alarms.
5. Re-create the whole environment from code, then tear it down.

---

*End of module theory. Continue to the labs and projects for hands-on implementation.*