# 🚀 AGI Agents: Autonomous Intelligence Collection

This repository houses a suite of **specialized AI agents** designed to automate complex, data-heavy tasks. Each agent is built as a modular component, leveraging advanced Language Models to act as an autonomous layer between raw data and actionable intelligence.

---

## 🏛️ Philosophy & Architecture

The goal of this collection is to create a library of agents that are:
- **Autonomous**: Handling end-to-end workflows with minimal human intervention.
- **Modular**: Every agent exists in its own isolated environment (folder) with dedicated dependencies.
- **Scalable**: Containerized using Docker for easy deployment across any infrastructure.
- **Intelligence-First**: Using **Google Gemini** and modern LLM orchestration to ensure high-quality reasoning and summarization.

---

## 📁 Repository Organization

To maintain clarity as the collection grows, the project follows a strict structure:
- **Individual Folders**: Each agent has its own directory containing its core logic, configuration, and environment setup.
- **Universal Deployment**: Every agent includes a `Dockerfile` and `docker-compose.yml` for instant setup.
- **Secrets Management**: Local environment variables are used to keep API keys and credentials secure.

---

## 🛠️ Global Requirements
- **Docker & Docker Compose**
- **Python 3.10+** (for local development)
- **Google Gemini API Key** (standard for most agents in this collection)

---
*Building the foundation for autonomous workflows.*
