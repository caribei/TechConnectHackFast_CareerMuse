# CareerMuse — Personalized Growth & Coaching Agent

Small prototype demonstrating an AI-assisted coaching agent for developers.

Quick start

1. Run the CLI suggestions:

```bash
python cli.py suggest --role frontend
```

2. Generate a learning path:

```bash
python cli.py path React --level beginner
```

Web UI

Run the lightweight Flask demo:

```bash
python -m pip install -r requirements.txt
python webapp/app.py
# Then open http://localhost:8000 in your browser
```

CI

This repo includes a GitHub Actions workflow at `.github/workflows/ci.yml` that runs tests on push/PR.

Notes

- `careermuse.copilot_cli.generate_tasks_with_copilot` is a stub — replace with Copilot CLI SDK calls when integrating.
- `careermuse.mcp_integration.sync_user_goals` is a simple local stub for MCP goal sync.
