"""
Viability Score Formula:
  Viability Score = (
      market_score  * 0.30 +
      (100 - risk_score) * 0.25 +
      monetization_score * 0.25 +
      mvp_score * 0.10 +
      investor_score * 0.10
  )

Ranges:
  80-100: Exceptional — Pursue aggressively
  60-79:  Strong — Validate with customers ASAP
  40-59:  Moderate — Needs significant refinement
  20-39:  Weak — Pivot or rethink core assumptions
  0-19:   Critical — Major issues, reconsider entirely
"""


def compute_viability_score(
    market_score: int,
    risk_score: int,
    monetization_score: int,
    mvp_score: int,
    investor_score: int,
) -> dict:
    """
    Compute the weighted viability score.

    Args:
        market_score: 0-100 (higher = better market)
        risk_score: 0-100 (higher = riskier — inverted in formula)
        monetization_score: 0-100 (higher = clearer monetization)
        mvp_score: 0-100 (higher = easier to build)
        investor_score: 0-100 (higher = more investable)

    Returns:
        dict with score, grade, label, breakdown
    """
    # Clamp all inputs to [0, 100]
    def clamp(v):
        return max(0, min(100, int(v)))

    m = clamp(market_score)
    r = clamp(risk_score)
    mo = clamp(monetization_score)
    mv = clamp(mvp_score)
    inv = clamp(investor_score)

    weighted = (
        m * 0.30
        + (100 - r) * 0.25
        + mo * 0.25
        + mv * 0.10
        + inv * 0.10
    )

    final = round(weighted, 1)

    if final >= 80:
        grade = "A"
        label = "Exceptional — Pursue aggressively"
        color = "#00d97e"
    elif final >= 60:
        grade = "B"
        label = "Strong — Validate with customers ASAP"
        color = "#6fdc8c"
    elif final >= 40:
        grade = "C"
        label = "Moderate — Needs significant refinement"
        color = "#f1c21b"
    elif final >= 20:
        grade = "D"
        label = "Weak — Pivot or rethink core assumptions"
        color = "#ff832b"
    else:
        grade = "F"
        label = "Critical — Major issues, reconsider entirely"
        color = "#fa4d56"

    return {
        "score": final,
        "grade": grade,
        "label": label,
        "color": color,
        "breakdown": {
            "market": {"raw": m, "weight": "30%", "contribution": round(m * 0.30, 1)},
            "risk_adjusted": {"raw": 100 - r, "weight": "25%", "contribution": round((100 - r) * 0.25, 1)},
            "monetization": {"raw": mo, "weight": "25%", "contribution": round(mo * 0.25, 1)},
            "mvp_feasibility": {"raw": mv, "weight": "10%", "contribution": round(mv * 0.10, 1)},
            "investor_appeal": {"raw": inv, "weight": "10%", "contribution": round(inv * 0.10, 1)},
        },
    }
