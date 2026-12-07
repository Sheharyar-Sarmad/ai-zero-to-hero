# Docker & AWS: Node.js Server Deployment Guide

**Project:** `node_server` (a small Node app + MongoDB)
**Goal:** run it in Docker locally, then deploy it once on an AWS EC2 server, test it, and **delete everything**.

> You don't need to know Node. `app.js` is a server on **port 5050** that talks to **MongoDB**.
> This is a **learning deployment**, not a production setup.

---

## 0. Why do we need this?

| Problem | Fix |
| --- | --- |
| "Works on my laptop, not yours" | **Docker** packs the app and what it needs into one box |
| "I must install MongoDB by hand" | Run MongoDB from a ready-made Docker image |
| "Starting many things is confusing" | **Docker Compose**: one file, one command |
| "My laptop can't serve the world" | **AWS EC2**: a computer in the cloud |

```mermaid
flowchart LR
    A["💻 Laptop"] -->|Docker build| B["📦 Image"] -->|push| H["Docker Hub"] -->|pull| C["☁️ EC2 server"] --> D["🌍 Browser"]
```

---

# PART 1: DOCKER (LOCAL)

## 1. Key words

| Word | Easy meaning |
| --- | --- |
| **Dockerfile** | The recipe |
| **Image** | The packed box made from the recipe |
| **Container** | The box when it is running |
| **Registry** | A website that stores images (Docker Hub) |

```mermaid
flowchart LR
    R["Dockerfile"] -->|build| I["Image"] -->|run| C["Container"]
```

## 2. Common commands

| Want | Command |
| --- | --- |
| Build image | `docker build -t myapp:1.0 .` |
| Run it | `docker run -d -p 5050:5050 --name app myapp:1.0` |
| Running containers | `docker ps` (`-a` includes stopped) |
| Read output/errors | `docker logs app` |
| Go inside | `docker exec -it app sh` |
| Stop / delete | `docker stop app` / `docker rm app` |

Flags: `-d` background · `-p` open a port · `--name` name it · `-e` set a variable.
A container lives only as long as its app runs. Stopped right away = app crashed → read `docker logs`.

## 3. Layers and caching

Every Dockerfile line is a **layer**, and Docker caches layers. Put rarely-changing steps (install packages) first and often-changing steps (your code) last, so rebuilds are fast.

## 4. Port mapping

`-p OUTSIDE:INSIDE`. Example: `-p 8080:5050` = computer port 8080 → container port 5050.

```mermaid
flowchart LR
    B["Browser :8080"] -->|"-p 8080:5050"| C["Container :5050"]
```

## 5. Volumes and networks

- **Volume:** storage outside the container, so MongoDB data survives container removal.
- **Network:** containers in one Compose project reach each other by **service name**. The app uses `mongo:27017`, **not** `localhost` (inside a container, `localhost` means itself).

## 6. Our Dockerfile

```dockerfile
FROM node:20-alpine
WORKDIR /testapp
COPY package*.json ./
RUN npm ci --omit=dev
COPY . .
EXPOSE 5050
CMD ["node", "app.js"]
```

| Line | Meaning |
| --- | --- |
| `FROM` | Small Linux with Node 20 |
| `WORKDIR` | Work inside `/testapp` |
| `COPY package*.json` + `RUN npm ci` | Install packages first (cached layer) |
| `COPY . .` | Copy your code |
| `EXPOSE 5050` | A note: the app uses 5050 (does not open the port) |
| `CMD` | Command that starts the app |

**`.dockerignore`**

```text
node_modules
.env
.git
```

Keeps junk and secrets out of the image. `express`, `mongodb`, `dotenv`, `morgan` must be under `dependencies` in `package.json` (we use `--omit=dev`).

## 7. Local Docker Compose

**`docker-compose.yml`** (builds from source)

```yaml
services:
  app:
    build: .
    ports:
      - "5050:5050"
    environment:
      MONGO_URI: "mongodb://${MONGO_USER}:${MONGO_PWD}@mongo:27017/?authSource=admin"
    depends_on:
      mongo:
        condition: service_healthy

  mongo:
    image: mongo:7
    environment:
      MONGO_INITDB_ROOT_USERNAME: ${MONGO_USER}
      MONGO_INITDB_ROOT_PASSWORD: ${MONGO_PWD}
    volumes:
      - mongo_data:/data/db
    healthcheck:
      test: ["CMD", "mongosh", "--quiet", "--eval", "db.adminCommand('ping').ok"]
      interval: 10s
      timeout: 5s
      retries: 6

volumes:
  mongo_data:
```

**`.env`** (never commit it)

```env
MONGO_USER=admin
MONGO_PWD=YOUR_STRONG_PASSWORD
```

```bash
docker compose up -d --build   # start
docker compose logs -f app     # watch output
docker compose down            # stop (data stays)
docker compose down -v         # stop AND delete data
```

**Test:** open `http://localhost:5050/all-users` → JSON with sample users.

The healthcheck + `depends_on` make the app wait for MongoDB (the app exits if MongoDB isn't ready).

---

# PART 2: DOCKER HUB

Docker Hub stores our image so the EC2 server can **pull** and run it. Run on your PC (PowerShell):

```powershell
docker build -t fdasf/node-server-learning:1.0 .
docker login
docker push fdasf/node-server-learning:1.0
```

```mermaid
flowchart LR
    P["💻 PC"] -->|push| H["Docker Hub<br/>fdasf/node-server-learning:1.0"] -->|pull| E["☁️ EC2"]
```

> **Troubleshooting note:** our first push failed with a **network timeout**. We rebuilt the image, pushed again, and it succeeded. If a push times out, just retry.

Never put passwords in an image; anyone who can pull it can read them.

---

# PART 3: AWS BASICS

| Topic | Easy meaning |
| --- | --- |
| **Cloud / AWS** | Rent computers over the internet, pay for what you use |
| **Region / AZ** | Region = place in the world. AZ = separate data center inside it. Always check the region (top-right) |
| **IAM** | Who can do what. Turn on **MFA**; don't use root daily |
| **EC2** | A virtual server in the cloud |
| **Instance type** | Server size (CPU/RAM) |
| **AMI** | Template for the server's OS (we use Ubuntu) |
| **EBS** | The server's disk |
| **Key pair** | The `.pem` file used to log in with SSH |
| **Security group** | A firewall: only the ports you allow are open |
| **S3, VPC, RDS, Lambda, CloudWatch** | Files / private network / managed SQL database / run code without a server / logs and alarms |
| **Billing** | You pay for time, storage, and data. **Delete what you don't use** |

> **Cost warning:** don't assume EC2 is free. Check the **current AWS Free Tier / credit terms and pricing** for your account, and pick an instance type your account marks as eligible. Set a **Budget alert** first.

---

# PART 4: DEPLOY ON EC2

```mermaid
flowchart LR
    U["🌍 Browser"] -->|"port 80"| SG{"Security Group"} --> APP["app container :5050"] --> DB[("mongo container<br/>port 27017 private")]
```

### The steps

| # | Step |
| --- | --- |
| 1 | AWS Console → **EC2** |
| 2 | **Launch instance** → Ubuntu |
| 3 | Pick a small instance (temporary learning use; check pricing/free-tier eligibility) |
| 4 | Create a key pair and **download the `.pem`** |
| 5 | Security group at first: **SSH (22)** only |
| 6 | Connect from WSL with SSH |
| 7 | Install Docker Engine + Compose plugin |
| 8 | Pull the Docker Hub image |
| 9 | Create `~/node-app` |
| 10 | Create `compose.yaml` on EC2 |
| 11 | Create `.env` on EC2 |
| 12 | Start app + MongoDB with Compose |
| 13 | Add **HTTP (80)** to the security group |
| 14 | Open the public IPv4 URL in a browser |
| 15 | Check `/all-users` |
| 16 | **Terminate** the instance and check leftovers |

### Step 6: Connect (from WSL)

```bash
ssh -i /path/to/YOUR_KEY.pem ubuntu@YOUR_EC2_PUBLIC_IP
```

(`ubuntu` is the default user on Ubuntu. If SSH says the key is "too open": `chmod 400 YOUR_KEY.pem`.)

### Step 7: Install Docker (official repository)

```bash
sudo apt update
sudo apt install -y ca-certificates curl
sudo install -m 0755 -d /etc/apt/keyrings
sudo curl -fsSL https://download.docker.com/linux/ubuntu/gpg -o /etc/apt/keyrings/docker.asc
sudo chmod a+r /etc/apt/keyrings/docker.asc
echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.asc] https://download.docker.com/linux/ubuntu $(. /etc/os-release && echo "${UBUNTU_CODENAME:-$VERSION_CODENAME}") stable" | sudo tee /etc/apt/sources.list.d/docker.list > /dev/null
sudo apt update
sudo apt install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
```

Verify:

```bash
sudo docker run hello-world
```

(These are Docker's standard Ubuntu steps; if they ever change, follow Docker's official install page.) We type **`sudo docker`** every time, so no extra user-group setup is needed.

### Steps 8–12: Pull, files, start

```bash
sudo docker pull fdasf/node-server-learning:1.0
mkdir -p ~/node-app
cd ~/node-app
```

Create **`compose.yaml`** here (`nano compose.yaml`):

```yaml
services:
  app:
    image: fdasf/node-server-learning:1.0
    ports:
      - "80:5050"
    environment:
      MONGO_URI: "mongodb://${MONGO_USER}:${MONGO_PWD}@mongo:27017/?authSource=admin"
    depends_on:
      mongo:
        condition: service_healthy
    restart: unless-stopped

  mongo:
    image: mongo:7
    environment:
      MONGO_INITDB_ROOT_USERNAME: ${MONGO_USER}
      MONGO_INITDB_ROOT_PASSWORD: ${MONGO_PWD}
    volumes:
      - mongo_data:/data/db
    healthcheck:
      test: ["CMD", "mongosh", "--quiet", "--eval", "db.adminCommand('ping').ok"]
      interval: 10s
      timeout: 5s
      retries: 6
    restart: unless-stopped

volumes:
  mongo_data:
```

Create **`.env`** here (`nano .env`):

```env
MONGO_USER=admin
MONGO_PWD=YOUR_STRONG_PASSWORD
```

> Use a **new strong password**. **Never commit `.env`** and never bake credentials into the Docker image.

Then run:

```bash
chmod 600 .env
sudo docker compose config
sudo docker compose up -d
sudo docker compose ps
sudo docker compose logs app
```

| Command | What it does |
| --- | --- |
| `sudo docker pull ...` | Downloads our image from Docker Hub |
| `mkdir -p ~/node-app` / `cd` | Makes and enters the project folder |
| `chmod 600 .env` | Only you can read the password file |
| `sudo docker compose config` | Checks the file and shows it with `.env` values filled in (catches typos) |
| `sudo docker compose up -d` | Starts app + MongoDB in the background |
| `sudo docker compose ps` | Shows status (MongoDB should be **healthy**) |
| `sudo docker compose logs app` | Shows app output (look for "Connected to MongoDB!") |

### Local vs EC2 Compose

| | Local | EC2 (production-style) |
| --- | --- | --- |
| App source | **Builds** from your code | **Pulls** image from Docker Hub |
| Port mapping | `5050:5050` | `80:5050` (public port 80 → container 5050) |
| File location | In the project folder | Created directly on EC2 (not copied from the project) |
| MongoDB | Private in Docker network | Private in Docker network, **27017 not exposed** |
| Restart policy | Not set | `unless-stopped` |

---

# PART 5: SECURITY GROUP, URL, RESULT

### Why the first attempt timed out

The security group allowed **SSH (22)** but not **HTTP (80)**, so the firewall dropped browser traffic. **Timeout = firewall problem.** Fix: add an inbound rule.

| Type | Port | Source |
| --- | ---: | --- |
| SSH | 22 | My IP |
| HTTP | 80 | `0.0.0.0/0` |

HTTP port 80 lets browser traffic reach the Node app. Do **not** open 27017 (MongoDB).

### Real result

- ✅ Image pushed to Docker Hub
- ✅ EC2 pulled the image
- ✅ Node app container started
- ✅ MongoDB container became healthy
- ✅ App connected to MongoDB
- ✅ `/all-users` returned JSON in the browser

> The endpoint exposed sample user data to the whole internet. Use **fake data** for public tests, or protect the endpoint.

---

# PART 6: CLEAN UP

| | Stop | Terminate |
| --- | --- | --- |
| Instance | Can be started again | **Permanently deleted** |
| Costs | Some storage / IP-related costs may remain | Compute stops; root EBS volume is normally deleted if "delete on termination" is on |

We **terminated** the instance after testing. Then check:

- [ ] **EC2 → Instances:** state is `Terminated`
- [ ] **EC2 → Volumes:** delete unused leftover volumes
- [ ] **EC2 → Snapshots:** delete unused snapshots
- [ ] **Elastic IPs:** release unused addresses
- [ ] **Billing / Cost Explorer:** look for remaining charges (it can take a day to update)

The **Docker Hub image stays** until you delete that repository separately.

---

## Quick problem solver

| Problem | Likely reason | Fix |
| --- | --- | --- |
| Browser times out on EC2 | Port 80 not allowed | Add HTTP 80 inbound rule |
| SSH times out | Your IP changed | Update the SSH rule to My IP |
| `docker push` timeout | Network problem | Retry (rebuild if needed) |
| Container stops right away | App crashed | `sudo docker compose logs app` |
| `MONGO_URI is missing` | Variable not passed | Check `.env` is next to `compose.yaml` |
| `ECONNREFUSED 127.0.0.1:27017` | Used `localhost` | Use `mongo` in the URI |
| `Cannot find module 'morgan'` | Package in devDependencies | Move to `dependencies` |
| `exec format error` | Image built for a different CPU (e.g. ARM) | Build with `--platform linux/amd64` |

**Timeout** = firewall. **Connection refused** = nothing is listening.

## Safety checklist

- [ ] No passwords in Dockerfile, image, or Git; `.env` ignored
- [ ] MongoDB port 27017 never exposed
- [ ] SSH only from **My IP**
- [ ] No real keys, IPs, or instance IDs shared in docs
- [ ] MFA on, budget alert on
- [ ] Instance terminated and leftovers checked
- [ ] Remember: this is **not** production-ready (no HTTPS, backups, or monitoring)