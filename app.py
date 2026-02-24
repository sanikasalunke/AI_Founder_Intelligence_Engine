import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from flask import Flask, render_template, request, jsonify
from agents.agents import (
    run_idea_generation,
    run_market_validation,
    run_risk_analysis,
    run_monetization,
    run_mvp_architect,
    run_investor_attack,
)
from scoring.scoring_engine import compute_viability_score

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    try:
        skills = request.form.get("skills", "").strip()
        interests = request.form.get("interests", "").strip()
        budget = request.form.get("budget", "").strip()
        time_commitment = request.form.get("time_commitment", "").strip()
        risk_tolerance = request.form.get("risk_tolerance", "").strip()

        if not all([skills, interests, budget, time_commitment, risk_tolerance]):
            return render_template("index.html", error="All fields are required.")

        # --- Sequential Agent Orchestration ---
        idea = run_idea_generation(skills, interests, budget, time_commitment, risk_tolerance)
        market = run_market_validation(idea)
        risk = run_risk_analysis(idea, market)
        monetization = run_monetization(idea, market)
        mvp = run_mvp_architect(idea, monetization)
        investor = run_investor_attack(idea, market, risk, monetization, mvp)

        # --- Scoring ---
        viability = compute_viability_score(
            market_score=market.get("market_score", 50),
            risk_score=risk.get("risk_score", 50),
            monetization_score=monetization.get("monetization_score", 50),
            mvp_score=mvp.get("mvp_score", 50),
            investor_score=investor.get("investor_score", 50),
        )

        return render_template(
            "result.html",
            idea=idea,
            market=market,
            risk=risk,
            monetization=monetization,
            mvp=mvp,
            investor=investor,
            viability=viability,
            founder={
                "skills": skills,
                "interests": interests,
                "budget": budget,
                "time_commitment": time_commitment,
                "risk_tolerance": risk_tolerance,
            },
        )

    except RuntimeError as e:
        return render_template("index.html", error=str(e))
    except Exception as e:
        return render_template("index.html", error=f"Unexpected error: {str(e)}")


@app.route("/api/analyze", methods=["POST"])
def api_analyze():
    """JSON API endpoint for programmatic access."""
    try:
        data = request.get_json()
        skills = data.get("skills", "")
        interests = data.get("interests", "")
        budget = data.get("budget", "")
        time_commitment = data.get("time_commitment", "")
        risk_tolerance = data.get("risk_tolerance", "")

        idea = run_idea_generation(skills, interests, budget, time_commitment, risk_tolerance)
        market = run_market_validation(idea)
        risk = run_risk_analysis(idea, market)
        monetization = run_monetization(idea, market)
        mvp = run_mvp_architect(idea, monetization)
        investor = run_investor_attack(idea, market, risk, monetization, mvp)

        viability = compute_viability_score(
            market_score=market.get("market_score", 50),
            risk_score=risk.get("risk_score", 50),
            monetization_score=monetization.get("monetization_score", 50),
            mvp_score=mvp.get("mvp_score", 50),
            investor_score=investor.get("investor_score", 50),
        )

        return jsonify({
            "success": True,
            "idea": idea,
            "market": market,
            "risk": risk,
            "monetization": monetization,
            "mvp": mvp,
            "investor": investor,
            "viability": viability,
        })

    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500


if __name__ == "__main__":
    print("\n🚀 Founder Intelligence Engine")
    print("=" * 40)
    print("Open: http://localhost:5000")
    print("=" * 40)
    app.run(debug=True, host="0.0.0.0", port=5000)
