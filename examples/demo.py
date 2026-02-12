"""Small demo script showing typical CareerMuse flows."""
from careermuse import CareerMuseAgent
from careermuse.copilot_cli import generate_tasks_with_copilot


def run_demo():
    agent = CareerMuseAgent(data_dir="data")

    print("Suggestions for backend role:")
    for s in agent.suggest_skills(role="backend"):
        print("-", s)

    print("\nLearning path for Python (beginner):")
    path = agent.generate_learning_path("python", level="beginner")
    for step in path["steps"]:
        print("-", step[0], ":", step[1])

    print("\nCreating a mission for Docker:")
    mission = agent.create_challenge_mission("Docker", difficulty="easy")
    for t in mission["tasks"]:
        print("-", t)

    print("\nRecording progress and showing it back:")
    agent.record_progress("alice", "Python", delta=2, note="Completed tutorial")
    print(agent.get_progress("alice"))

    print("\nCopilot tasks (stub):")
    for t in generate_tasks_with_copilot("Build a REST API", count=3):
        print("-", t)


if __name__ == "__main__":
    run_demo()
