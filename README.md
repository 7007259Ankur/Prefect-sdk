# 🚀 Prefect + FastAPI Style Learning (Deployments, Triggering, Workers, Config)

## 📌 Overview

This project documents hands-on learning of **Prefect (v3)** focusing on:

* Creating and serving flows
* Triggering deployments using SDK
* Understanding workers
* Debugging common errors (404, 401, CRASHED)
* Using `.env` vs `settings.py`
* Local vs Remote Prefect setups

---

## 🧠 Core Concepts

### 🔹 1. Prefect Architecture

```text
Flow → Deployment → Worker → Flow Run
```

| Component        | Role                       |
| ---------------- | -------------------------- |
| Flow             | Python function            |
| Deployment       | Registered version of flow |
| run_deployment() | Trigger                    |
| Worker           | Executes flow              |

---

## 🔹 2. Creating a Flow

```python
from prefect import flow

@flow
def my_flow():
    print("Hello from Prefect 🚀")
```

---

## 🔹 3. Creating Deployment (Prefect v3)

```python
if __name__ == "__main__":
    my_flow.serve(name="test-deployment")
```

Run:

```bash
python flow.py
```

👉 This:

* Registers deployment
* Starts serving locally

---

## 🔹 4. Triggering Deployment (SDK)

```python
import asyncio
from prefect.deployments import run_deployment

async def trigger():
    await run_deployment("my-flow/test-deployment")

asyncio.run(trigger())
```

---

## 🔥 Important Rule

```text
Deployment name format = "flow-name/deployment-name"
```

Example:

```text
my-flow/test-deployment
```

---

## 🔹 5. Worker (Execution Engine)

Start worker:

```bash
prefect worker start --pool default
```

👉 Without worker:

```text
Status: Not Ready ❌
No runs ❌
```

👉 With worker:

```text
Flow runs execute ✅
```

---

## 🔹 6. Common Errors & Fixes

---

### ❌ Error 1: Deployment not found (404)

```text
Deployment not found
```

✅ Fix:

* Run `flow.py` with `.serve()`
* Check name format (`my-flow/...`)

---

### ❌ Error 2: WebSocket 401 Unauthorized

```text
HTTP 401 (Unauthorized)
```

📌 Cause:

* Missing `PREFECT_API_KEY`

---

### ❌ Error 3: CRASHED flow

```text
Flow run exited with non-zero status
```

📌 Causes:

* Worker not running
* Environment mismatch
* Auth failure

---

### ❌ Error 4: Not Ready (UI)

```text
Status: Not Ready
```

📌 Cause:

* No worker connected

---

## 🔹 7. Local vs Remote Prefect

---

### 🟢 Local (Recommended for learning)

```bash
prefect server start
```

```env
PREFECT_API_URL=http://127.0.0.1:4200/api
```

✅ No API key needed
✅ Easy debugging

---

### 🔴 Remote (Production)

```env
PREFECT_API_URL=https://your-server/api
PREFECT_API_KEY=your_token
```

❗ Requires API key
❗ Worker must authenticate

---

## 🔹 8. `.env` vs `settings.py`

---

### ✅ Using `.env`

```env
PREFECT_API_URL=http://127.0.0.1:4200/api
```

Load using:

```python
from dotenv import load_dotenv
```

---

### ✅ Using `settings.py`

```python
import os

class Settings:
    PREFECT_API_URL = "http://127.0.0.1:4200/api"

settings = Settings()

os.environ["PREFECT_API_URL"] = settings.PREFECT_API_URL
```

---

### 🔥 Important Rule

```text
Set environment variables BEFORE importing Prefect
```

---

## 🔹 9. Final Working Flow

```text
settings.py → os.environ → Prefect SDK → API → Deployment → Worker → Execution
```

---

## 🔹 10. CLI Commands Cheat Sheet

```bash
# Start local server
prefect server start

# Run flow (create deployment)
python flow.py

# Start worker
prefect worker start --pool default

# Trigger deployment (CLI)
prefect deployment run "my-flow/test-deployment"

# Trigger deployment (Python)
python main.py
```

---

## 🔥 Key Learnings

* Prefect uses **API + Worker model**
* `serve()` replaces old `deploy()` for local use
* Workers are mandatory for execution
* API key required for remote Prefect
* Flow name uses **hyphen (-)** not underscore (_)
* Environment variables must be set before Prefect import

---

## 🚀 Real-World Understanding

You built a system like:

```text
Client → Prefect API → Deployment → Worker → Flow Run
```

---

## 🚀 Next Steps

* Dockerize Prefect + Worker
* Use Redis / DB inside flows
* Add retries & scheduling
* Production deployment with Prefect Cloud

---

## 👨‍💻 Author

Ankur Gupta
B.Tech CSE | Backend & Systems Enthusiast 🚀

---
