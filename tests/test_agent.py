import tempfile
from careermuse.agent import CareerMuseAgent


def test_suggest_and_paths():
    with tempfile.TemporaryDirectory() as td:
        agent = CareerMuseAgent(data_dir=td)
        skills = agent.suggest_skills(role="ml", interests=["ai"])
        assert "Python" in skills
        path = agent.generate_learning_path("python", level="beginner")
        assert "steps" in path and len(path["steps"]) > 0


def test_mission_and_progress():
    with tempfile.TemporaryDirectory() as td:
        agent = CareerMuseAgent(data_dir=td)
        mission = agent.create_challenge_mission("Kubernetes", difficulty="medium")
        assert mission["skill"] == "Kubernetes"
        r = agent.record_progress("bob", "Kubernetes", delta=3, note="Did labs")
        p = agent.get_progress("bob")
        assert p["Kubernetes"]["score"] == 3
