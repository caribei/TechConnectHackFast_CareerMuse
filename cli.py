import argparse
from careermuse import CareerMuseAgent
from careermuse.copilot_cli import generate_tasks_with_copilot
from careermuse.mcp_integration import sync_user_goals


def main():
    parser = argparse.ArgumentParser(description="CareerMuse - Personalized Growth & Coaching Agent")
    sub = parser.add_subparsers(dest="cmd")

    s1 = sub.add_parser("suggest", help="Suggest skills")
    s1.add_argument("--role", help="Role (frontend, backend, ml, devops)")
    s1.add_argument("--interest", action="append", help="Interest tags (repeatable)")

    s2 = sub.add_parser("path", help="Generate learning path")
    s2.add_argument("skill", help="Skill name")
    s2.add_argument("--level", default="beginner")

    s3 = sub.add_parser("mission", help="Create challenge mission")
    s3.add_argument("skill")
    s3.add_argument("--difficulty", default="medium")

    s4 = sub.add_parser("record", help="Record progress")
    s4.add_argument("user")
    s4.add_argument("skill")
    s4.add_argument("--delta", type=int, default=1)
    s4.add_argument("--note")

    s5 = sub.add_parser("progress", help="Get progress for user")
    s5.add_argument("user")

    s6 = sub.add_parser("copilot-tasks", help="Generate tasks via Copilot CLI (stub)")
    s6.add_argument("prompt")

    s7 = sub.add_parser("sync-goals", help="Sync goals to MCP stub")
    s7.add_argument("user")
    s7.add_argument("--goals", help="JSON string of goals")

    args = parser.parse_args()
    agent = CareerMuseAgent()

    if args.cmd == "suggest":
        skills = agent.suggest_skills(role=args.role, interests=args.interest)
        print("Suggested skills:")
        for s in skills:
            print("-", s)

    elif args.cmd == "path":
        path = agent.generate_learning_path(args.skill, level=args.level)
        print("Learning path:")
        for step in path["steps"]:
            print(f"- {step[0]}: {step[1]}")

    elif args.cmd == "mission":
        m = agent.create_challenge_mission(args.skill, difficulty=args.difficulty)
        print("Mission:")
        for t in m["tasks"]:
            print("-", t)
        print("Estimated:", m["estimated"])

    elif args.cmd == "record":
        res = agent.record_progress(args.user, args.skill, delta=args.delta, note=args.note)
        print("Recorded:", res)

    elif args.cmd == "progress":
        p = agent.get_progress(args.user)
        print("Progress:")
        print(p)

    elif args.cmd == "copilot-tasks":
        tasks = generate_tasks_with_copilot(args.prompt)
        print("Copilot tasks (stub):")
        for t in tasks:
            print("-", t)

    elif args.cmd == "sync-goals":
        import json as _j
        goals = {}
        if args.goals:
            try:
                goals = _j.loads(args.goals)
            except Exception:
                print("Invalid JSON for --goals")
                return
        path = sync_user_goals(args.user, goals)
        print("Synced goals to", path)

    else:
        parser.print_help()


if __name__ == "__main__":
    main()
