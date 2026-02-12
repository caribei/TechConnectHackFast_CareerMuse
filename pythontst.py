import os
import textwrap
import json

base = 'careermuse'
paths = [
    f"{base}/.well-known",
    f"{base}/demo",
    f"{base}/docs",
    f"{base}/packages/agent/src/prompts",
    f"{base}/packages/agent/src/clients",
    f"{base}/packages/mcp-tools/src",
    f"{base}/packages/vscode-extension/src",
    f"{base}/packages/vscode-extension/media",
    f"{base}/data",
]

for p in paths:
    os.makedirs(p, exist_ok=True)

# README.md (fixed multiline string)
readme = textwrap.dedent("""
# CareerMuse — Personalized Growth & Coaching Agent

CareerMuse is an AI-powered career coach for developers and cloud architects. It learns your goals, evaluates your skills, generates adaptive learning paths and weekly missions, and tracks progress using lightweight MCP-style tools.

## ✨ Highlights
- Skill assessment → JSON skill map
- Personalized 4-week learning plan generator
- Weekly missions tailored to goal
- Progress tracking (local JSON storage)
- VS Code Extension UI panel
- Simple REST endpoints to simulate MCP tools

## 🧱 Monorepo Structure
""")

for p in paths:
    readme += f"- `{p}`: {p.split('/')[-1].capitalize()} related code and assets\n"

if __name__ == '__main__':
    print(readme)