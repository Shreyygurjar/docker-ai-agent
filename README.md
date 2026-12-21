<div align="center">

# 🐳 Docker AI Agent
### Natural-Language Docker Monitoring & Log Diagnostics
<img width="832" height="861" alt="Screenshot 2026-12-21 143823" src="https://github.com/user-attachments/assets/d26b601c-33bb-4cd7-8b02-ee4b16f0ecc9" />

<p>
  <img src="https://img.shields.io/badge/Python-3.13-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.13" />
  <img src="https://img.shields.io/badge/Docker-Enabled-2496ED?style=for-the-badge&logo=docker&logoColor=white" alt="Docker" />
  <img src="https://img.shields.io/badge/CLI-Interactive-00C853?style=for-the-badge&logo=gnubash&logoColor=white" alt="Interactive CLI" />
  <img src="https://img.shields.io/badge/OS-Windows%20%7C%20Linux-0078D4?style=for-the-badge&logo=windows&logoColor=white" alt="OS" />
  <img src="https://img.shields.io/badge/Status-Active-FF6F00?style=for-the-badge" alt="Status" />
</p>

</div>

---

## 🚀 Overview

**Docker AI Agent** is a lightweight, interactive CLI assistant that lets you query, monitor, and troubleshoot your local Docker containers using natural language. Instead of memorizing long `docker ps`, `docker stats`, and `docker logs` flags, just ask the agent in plain English.

---

## ✨ Features

| Icon | Feature | Description |
| :---: | :--- | :--- |
| 🐳 | **Container Discovery** | List running and stopped containers along with their exit timestamps. |
| 📜 | **Instant Log Lookup** | Pull recent logs for any specific container (e.g., `devops-ecommerce-project-backend-1 logs`). |
| 📊 | **Resource Monitoring** | Quickly identify which container is consuming the most memory. |
| 🔄 | **Background Monitor Loop** | Dedicated `monitor_loop.py` module for continuous container checks. |
| 💬 | **Interactive Chat CLI** | Clean terminal chat loop with built-in example prompts and quick `exit`. |

---

## 🗂️ Project Structure

```text
docker-ai-agent/
├── agent/
│   ├── __init__.py
│   ├── ai_agent.py        # Main entry point (python -m agent.ai_agent)
│   ├── chat.py            # Natural-language query handling & responses
│   └── monitor_loop.py    # Continuous Docker health monitoring loop
├── config/                # Configuration files
├── tests/                 # Automated tests
├── tools/
│   ├── __init__.py
│   ├── docker_monitor.py  # Container status & metric inspection helpers
│   └── docker_service.py  # Core Docker API / CLI wrapper
└── .venv/                 # Local Python 3.13 virtual environment
