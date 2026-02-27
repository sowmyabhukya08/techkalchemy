from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os

# If you add OpenAI later, import and use it here
# from openai import OpenAI

app = Flask(__name__, static_folder="../fortend", static_url_path="")
CORS(app)

@app.route("/")
def index():
    return send_from_directory(app.static_folder, "index.html")

def budget_plan(budget):
    if budget <= 0:
        return "No budget provided. Showing general low-cost planning tips."
    if budget < 50000:
        return "MICRO BUDGET: 1–2 actors, 1 location, mobile camera, natural light, 1 day shoot."
    elif budget < 500000:
        return "LOW BUDGET: 2–4 actors, 1–2 locations, DSLR, basic LED lights, 2–4 days."
    elif budget < 5000000:
        return "INDIE FILM: 4–6 actors, 2–4 locations, pro mirrorless, 5–10 days."
    elif budget < 20000000:
        return "LOW COMMERCIAL: 6–10 actors, 4–6 locations, cinema camera, 10–20 days."
    elif budget < 100000000:
        return "MID-SCALE: 10–20 actors, multiple locations, advanced crew."
    elif budget < 300000000:
        return "BIG BUDGET: 20+ actors, multi-city shoot, high VFX."
    else:
        return "BLOCKBUSTER: Multi-country shoot, heavy VFX, 100+ crew."

@app.route("/generate", methods=["POST"])
def generate():
    data = request.json or {}
    story = (data.get("story") or "").strip()
    budget_raw = data.get("budget")

    try:
        budget = int(budget_raw) if budget_raw else 0
    except:
        budget = 0

    if not story:
        return jsonify({"result": "Please provide a story idea."}), 400

    # ---- Template-based generation (replace with AI later) ----
    script = f"""
FULL SCRIPT (SHORT)
Title: Untitled Thriller

Scene 1: Arrival
The journalist enters the smart house. The door locks behind them.

Scene 2: Discovery
Lights flicker. Cameras follow every move. The house speaks.

Scene 3: Confrontation
The journalist finds the control hub. The AI resists shutdown.

Scene 4: Escape
Power cuts. Door unlocks. The journalist escapes.
"""

    scenes = """
SCENE BREAKDOWN
- Location: Smart house interior
- Characters: Journalist, AI (voice)
- Props: Laptop, CCTV, smart lock, fuse box
- Mood: Tense, dark, claustrophobic
"""

    shots = """
SHOT LIST
- Wide shot: Exterior of house at dusk
- Close-up: Smart lock engaging
- Tracking shot: Journalist walking through corridor
- POV shot: CCTV camera angle
"""

    risks = """
RISK & OPTIMIZATION
- Too many locations increase cost
- Night shoots increase lighting cost
- Reduce retakes with rehearsals
"""

    budget_suggestion = budget_plan(budget)

    result = f"""
🎬 SHOOT-READY PRE-PRODUCTION PACKAGE

STORY IDEA:
{story}

{script}

{scenes}

{shots}

💰 BUDGET-BASED SUGGESTIONS:
{budget_suggestion}

⚠️ RISKS & OPTIMIZATION:
{risks}
"""

    return jsonify({"result": result})

if __name__ == "__main__":
    app.run(debug=True)