from flask import Flask, request, jsonify, render_template
from careermuse import CareerMuseAgent

app = Flask(__name__, static_folder="static", template_folder="templates")
agent = CareerMuseAgent(data_dir="data")


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/suggest", methods=["GET"])
def api_suggest():
    role = request.args.get("role")
    interests = request.args.getlist("interest")
    skills = agent.suggest_skills(role=role, interests=interests)
    return jsonify({"skills": skills})


@app.route("/api/path", methods=["GET"])
def api_path():
    skill = request.args.get("skill") or ""
    level = request.args.get("level", "beginner")
    path = agent.generate_learning_path(skill, level=level)
    return jsonify(path)


@app.route("/api/mission", methods=["GET"])
def api_mission():
    skill = request.args.get("skill") or ""
    difficulty = request.args.get("difficulty", "medium")
    mission = agent.create_challenge_mission(skill, difficulty=difficulty)
    return jsonify(mission)


@app.route("/api/progress", methods=["GET"])
def api_progress():
    user = request.args.get("user") or ""
    return jsonify(agent.get_progress(user))


@app.route("/api/record", methods=["POST"])
def api_record():
    body = request.get_json() or {}
    user = body.get("user")
    skill = body.get("skill")
    delta = int(body.get("delta", 1))
    note = body.get("note")
    if not user or not skill:
        return jsonify({"error": "user and skill required"}), 400
    res = agent.record_progress(user, skill, delta=delta, note=note)
    return jsonify(res)


if __name__ == "__main__":
    app.run(port=8000, debug=True)
