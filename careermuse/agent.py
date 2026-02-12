import json
import os
from pathlib import Path
from typing import List, Dict, Any


class CareerMuseAgent:
    def __init__(self, data_dir: str = "data"):
        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(parents=True, exist_ok=True)
        self.progress_file = self.data_dir / "progress.json"
        if not self.progress_file.exists():
            self._write_json(self.progress_file, {})

    def _read_json(self, path: Path) -> Any:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write_json(self, path: Path, obj: Any) -> None:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(obj, f, indent=2)

    def suggest_skills(self, role: str = None, interests: List[str] = None) -> List[str]:
        interests = interests or []
        role_map = {
            "frontend": ["JavaScript", "TypeScript", "React", "CSS", "Accessibility"],
            "backend": ["C#", "Python", "Databases", "Distributed Systems", "APIs"],
            "ml": ["Python", "PyTorch", "TensorFlow", "ML Ops", "Data Engineering"],
            "devops": ["Kubernetes", "Docker", "CI/CD", "Terraform", "Monitoring"],
        }
        base = ["Problem Solving", "Debugging", "Testing"]
        skills = set(base)
        if role and role.lower() in role_map:
            skills.update(role_map[role.lower()])
        for it in interests:
            # lightweight interest matching
            if it.lower() in ("ai", "ml", "machine learning"):
                skills.update(role_map.get("ml", []))
            if it.lower() in ("web", "frontend"):
                skills.update(role_map.get("frontend", []))
        return sorted(skills)

    def generate_learning_path(self, skill: str, level: str = "beginner") -> Dict[str, Any]:
        skill = skill.capitalize()
        templates = {
            "beginner": [
                ("Overview", f"Read an intro article about {skill}"),
                ("Core Concepts", f"Study core {skill} principles"),
                ("Small Project", f"Build a small {skill} demo"),
            ],
            "intermediate": [
                ("Deep Dive", f"Implement advanced {skill} features"),
                ("Testing", f"Add tests and CI for your {skill} project"),
                ("Optimization", f"Profile and optimize {skill} code"),
            ],
            "advanced": [
                ("Architecture", f"Design scalable systems using {skill}"),
                ("Leadership", f"Mentor others on {skill}"),
                ("Research", f"Explore cutting-edge {skill} trends"),
            ],
        }
        steps = templates.get(level.lower(), templates["beginner"])
        return {"skill": skill, "level": level, "steps": steps}

    def create_challenge_mission(self, skill: str, difficulty: str = "medium") -> Dict[str, Any]:
        tasks = []
        if difficulty == "easy":
            tasks = [f"Do a 1-hour tutorial on {skill}", f"Create a 1-file example using {skill}"]
            est = "1-3 hours"
        elif difficulty == "hard":
            tasks = [f"Design a production-ready {skill} component", f"Write integration tests and docs for it"]
            est = "10-20 hours"
        else:
            tasks = [f"Implement a medium complexity {skill} feature", f"Add unit tests and CI"]
            est = "3-8 hours"
        return {"skill": skill, "difficulty": difficulty, "tasks": tasks, "estimated": est}

    def record_progress(self, user_id: str, skill: str, delta: int = 1, note: str = None) -> Dict[str, Any]:
        data = self._read_json(self.progress_file)
        user = data.setdefault(user_id, {})
        user_skill = user.setdefault(skill, {"score": 0, "notes": []})
        user_skill["score"] += int(delta)
        if note:
            user_skill["notes"].append(note)
        self._write_json(self.progress_file, data)
        return {"user_id": user_id, "skill": skill, "score": user_skill["score"]}

    def get_progress(self, user_id: str) -> Dict[str, Any]:
        data = self._read_json(self.progress_file)
        return data.get(user_id, {})
