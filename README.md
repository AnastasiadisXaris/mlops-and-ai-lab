# MLOps and AI Lab

![Repo Size](https://img.shields.io/github/repo-size/AnastasiadisXaris/mlops-and-ai-lab?color=2E75B6&style=flat-square)
![Last Commit](https://img.shields.io/github/last-commit/AnastasiadisXaris/mlops-and-ai-lab?color=00B0F0&style=flat-square)
![License](https://img.shields.io/github/license/AnastasiadisXaris/mlops-and-ai-lab?color=1F3864&style=flat-square)
![Status](https://img.shields.io/badge/status-active-brightgreen?style=flat-square)

Personal ecosystem for **MLOps engineering**, **AI system design**, **LLM applications**, and **production-grade backend development**.

This repository serves a dual purpose: a structured **knowledge base** for continuous learning and research, and a **portfolio lab** demonstrating applied MLOps and AI engineering skills.

> Προσωπικό ecosystem για MLOps, AI Engineering, LLM εφαρμογές και backend ανάπτυξη. Λειτουργεί ταυτόχρονα ως knowledge base και ως portfolio lab.

---

## 📂 Repository Structure

```text
mlops-and-ai-lab/
│
├── mlops/              # ML lifecycle, experiment tracking, serving, monitoring
├── architecture/       # System design patterns and infrastructure diagrams
├── devops/             # Docker, Kubernetes, CI/CD, IaC, cloud infrastructure
├── django/             # Backend engineering, APIs, SaaS patterns
├── llms/               # LLM applications, RAG, agents, fine-tuning, LLMOps
├── marketing-ai/       # Consumer analytics, conjoint analysis, recommender systems
├── datasets/           # Data management, schemas, embeddings, versioning
├── projects/           # Project architectures and implementation roadmaps
├── papers/             # Academic papers, literature reviews, research notes
├── notes/              # Engineering notes, experiments, ideas
└── tools/              # Curated AI/MLOps/DevOps tooling reference
```

---

## Getting Started

Clone the repository and run any of the self-contained examples. Each example has its own pinned `requirements.txt` — install it inside a virtual environment before running.

```bash
git clone https://github.com/AnastasiadisXaris/mlops-and-ai-lab.git
cd mlops-and-ai-lab
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
```

Or use the Makefile shortcuts from the repository root: `make install`, `make test`, `make lint`, `make docker-build`.

### 1. Model serving (FastAPI)

```bash
cd mlops/examples/serving
pip install -r requirements.txt
uvicorn app:app --reload --port 8000
```

Then, in another terminal:

```bash
curl http://localhost:8000/health
curl -X POST http://localhost:8000/predict -H "Content-Type: application/json" -d '{"features": [5.1, 3.5, 1.4, 0.2]}'
pytest test_app.py -v
```

Endpoints: `GET /health`, `GET /model-info`, `POST /predict`. Optional environment variable: `MLFLOW_TRACKING_URI`.

### 2. Experiment tracking (MLflow)

```bash
cd mlops/examples/tracking
pip install -r requirements.txt
python train_and_track.py
mlflow ui --port 5000
```

Trains a RandomForest on the Iris dataset and logs parameters, metrics and the model to MLflow. Open <http://localhost:5000> to inspect the run.

### 3. Monitoring & drift detection

```bash
cd mlops/examples/monitoring
pip install -r requirements.txt
python detect_drift.py
pytest test_detect_drift.py -v
```

PSI/KL drift detection on synthetic data.

### 4. RAG pipeline (FAISS + LLM)

Requires an Anthropic or OpenAI API key for the generation step.

```bash
cd llms/examples/rag
pip install -r requirements.txt
export ANTHROPIC_API_KEY=...   # or OPENAI_API_KEY=...
python rag_pipeline.py
pytest test_rag_pipeline.py -v
```

FAISS retrieval with sentence-transformers embeddings, generation via Anthropic/OpenAI.

### 5. Full local stack (Docker Compose)

Requires Docker. Brings up the API, MLflow, PostgreSQL, Redis, Prometheus and Grafana:

```bash
cd devops/docker
docker compose up -d
docker compose ps
docker compose down
```

| Service | Port |
|---|---|
| API | 8000 |
| MLflow | 5000 |
| PostgreSQL | 5432 |
| Redis | 6379 |
| Prometheus | 9090 |
| Grafana | 3000 |

### Tests & CI

GitHub Actions runs markdown/YAML lint, link checking, Ruff, and the example test suites (serving, monitoring, RAG, datasets) on every push. Locally, run each example's tests from its folder as shown above.

---

## ⚙️ MLOps

End-to-end machine learning lifecycle management.

| Topic | Description |
|---|---|
| Experiment Tracking | MLflow: metrics, parameters, artifacts |
| Model Registry | Versioning, staging, promotion workflows |
| Model Serving | FastAPI async inference, batching, validation |
| Monitoring & Drift | Data drift, model drift, performance degradation |
| Retraining | Trigger conditions, automated pipelines |
| Feature Store | Feature management and reuse |
| Templates | Model cards, experiment logs, project templates |

→ [`mlops/`](./mlops/)

---

## 🏗️ Architecture

Production-grade system design patterns for ML and AI systems.

| Document | Description |
|---|---|
| MLOps Pipeline | End-to-end ML lifecycle architecture |
| Docker Architecture | Multi-service Compose configurations |
| Kubernetes Architecture | Deployments, services, autoscaling, ingress |
| CI/CD Architecture | GitHub Actions: lint → test → build → deploy |
| LLM & RAG Architecture | Retrieval-augmented generation systems |
| Monitoring & Observability | Prometheus, Grafana, alerting |
| Security Architecture | JWT, OAuth2, RBAC, container scanning |
| System Design Patterns | Microservices, event-driven, CQRS |

→ [`architecture/`](./architecture/) · [`architecture/diagrams/`](./architecture/diagrams/)

---

## 🌐 DevOps

Infrastructure automation and cloud-native deployment engineering.

**Core areas:** Docker · Kubernetes · CI/CD · Terraform · Ansible · GitOps · Observability · Incident Response · Cloud · Networking · Security

→ [`devops/`](./devops/)

---

## 🐍 Django / SaaS

Production-ready backend engineering with Django.

**Core areas:** REST APIs · Authentication & Authorization · PostgreSQL · Redis · Celery · Multi-tenancy · ML Integration · WebSockets · Payments · Testing

→ [`django/`](./django/)

---

## 🤖 LLMs

Architecture, deployment, and operational practices for Large Language Models.

**Core areas:** Transformers · Prompt Engineering · RAG · Embeddings · Fine-Tuning · Agents · Quantization · LLMOps · Vector Databases · Safety & Alignment

→ [`llms/`](./llms/)

---

## 📊 Marketing AI

AI-driven consumer analytics and intelligent marketing systems.

**Core areas:** Conjoint Analysis · Consumer Preference Modeling · Recommendation Systems · Segmentation · Predictive Analytics · Sentiment Analysis · Behavioral Analytics · Marketing Mix Modeling

→ [`marketing-ai/`](./marketing-ai/)

---

## 🛠️ Core Stack

| Layer | Technologies |
|---|---|
| ML & Deep Learning | Python · PyTorch · Scikit-learn · Transformers |
| Serving | FastAPI · BentoML |
| Backend | Django · DRF · PostgreSQL · Redis · Celery |
| Experiment Tracking | MLflow |
| Containerization | Docker · Docker Compose |
| Orchestration | Kubernetes · Helm |
| CI/CD | GitHub Actions |
| Monitoring | Evidently AI · Prometheus · Grafana |
| LLM Stack | LangChain · LlamaIndex · Ollama · vLLM · ChromaDB |
| IaC | Terraform · Ansible |

---

## 📚 Papers & Notes

Structured academic research infrastructure for literature reviews, systematic reviews, and doctoral research notes covering ML, LLMs, conjoint analysis, decision theory, and consumer behavior.

→ [`papers/`](./papers/) · [`notes/`](./notes/)

---

## 🧪 Projects

Project architectures and implementation roadmaps across: AI apps · ML pipelines · LLM projects · RAG systems · Recommendation systems · SaaS platforms · Research prototypes.

→ [`projects/`](./projects/)

---

## Roadmap

This lab grows in the open. Checked items are implemented and runnable; unchecked items are planned — the folder structure already reserves a place for them.

### Implemented

- [x] FastAPI model serving example with tests
- [x] MLflow experiment tracking example
- [x] Drift detection (PSI/KL) example with tests
- [x] RAG pipeline (FAISS + sentence-transformers + LLM) with tests
- [x] Docker Compose stack: API, MLflow, PostgreSQL, Redis, Prometheus, Grafana
- [x] CI: lint, link check, Ruff, example tests
- [x] End-to-end project wiring the pieces together: train → track (MLflow) → serve (FastAPI) → monitor (drift/Prometheus) — see projects/end-to-end-mlops
- [x] Dockerfile.api aligned with the end-to-end project layout; Docker build job in CI
- [x] requirements.txt, run instructions and tests for datasets/scripts
- [x] Root pyproject.toml and Makefile for one-command setup and tests
- [x] Kubernetes manifests for the serving API
- [x] Helm chart for the serving API
- [x] Infrastructure as code example: Terraform
- [x] Ansible playbook example
- [x] Django & SaaS backend example (DRF, PostgreSQL, Redis, Celery)
- [x] Orchestration example: Prefect pipeline (train, evaluate, drift check)
- [x] Data versioning with DVC
- [x] Marketing AI example: churn prediction with risk segments

### Next

Nothing queued — see Planned below.

### Planned

Nothing planned yet — roadmap complete.

### Status note

Some areas of this repository (Django, Kubernetes, Terraform, Ansible, orchestration) are currently documented plans with reserved folder structure, not runnable code. The Core Stack table describes the target stack of the lab; the roadmap above tracks what is actually implemented.

---

## 📄 License

[MIT](./LICENSE) © 2026 Anastasiadis Xaris
