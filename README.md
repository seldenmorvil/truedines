# 🚴 Truedines - Cycling Manager

**Truedines** is a lightweight cycling management videogame built with modern web technologies.

---

## Tech Stack

| Area | Stack/Tools | Purpose |
|------|-------------|---------|
| Backend | Python 3.11, FastAPI, SQLAlchemy, SQLite | REST API for teams, riders, and race simulation |
| Frontend | React + Vite | Interactive web interface with responsive tables and modern UI |
| Database | SQLite | Lightweight relational storage for game data |
| Containers | Docker and Docker Compose | Reproducible multi-service setup (backend, frontend, Nginx proxy) |
| Web Server | Nginx | Serves the frontend (static files) and proxies API calls to the backend |
| Version Control | Git + GitHub Flow | Organised feature-based development |

- Frontend built with Vite → compiled into /frontend/dist.
- Nginx serves static frontend and routes /api to backend.
- Backend exposed internally at port 8000, powered by FastAPI.
- Database stored in /data/cycling.db.

---

## Installation and execution

### Clone the repository
```bash
git clone https://github.com/seldenmorvil/truedines.git
cd truedines
docker compose build
docker compose up
```

Then open http://localhost

Nginx serves the frontend and proxies API requests to the backend.

---

## License

This project is open-source and free for personal and educational use.

Commercial use or redistribution is not permitted without explicit permission.

See [LICENSE](./LICENSE) for full terms.
