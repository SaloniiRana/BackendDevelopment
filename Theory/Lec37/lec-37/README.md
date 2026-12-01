# Lecture 37: Deployment Environments & Configuration Management

## 1. Deployment Environments Comparison
| Environment | Purpose | Typical Setup |
| :--- | :--- | :--- |
| **Local** | Development, rapid iteration, and debugging | Developer laptop with Python, Node.js, or Docker Desktop |
| **Staging** | Pre-production integration and QA testing with production-like settings | Separate cloud instance or staging VPS |
| **Production** | Live application serving real end users with monitoring and backups | Managed cloud (AWS, Azure) or hardened production VPS |
| **Container Environment** | Reproducible execution across all stages | Docker host or Kubernetes cluster |

## 2. Local vs. VPS vs. Cloud
- **Local:** Fast feedback loop, but OS/runtime differences between teammates can cause "works on my machine" issues.
- **VPS (Virtual Private Server):** Gives full OS control, requiring the developer to manage OS patches, firewall rules, Docker, reverse proxies, backups, and security.
- **Managed Cloud (AWS, Azure, Render, etc.):** Provides managed compute, networking, scaling, and storage services with less infrastructure maintenance.

## 3. Configuration & Secrets Best Practices
- Store environment-specific values (`PORT`, `DATABASE_URL`, `API_KEY`) in environment variables rather than hardcoding them.
- Commit `.env.example` with placeholder keys, and add `.env` to `.gitignore` and `.dockerignore` so credentials are never leaked in Git history or Docker image layers.
