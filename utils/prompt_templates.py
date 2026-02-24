def idea_generation_prompt(skills: str, interests: str, budget: str, time_commitment: str, risk_tolerance: str) -> str:
    return f"""
You are an elite startup idea generation agent. Based on the founder profile below, generate ONE highly specific, viable startup idea.

FOUNDER PROFILE:
- Skills: {skills}
- Interests: {interests}
- Budget: {budget}
- Time Commitment: {time_commitment}
- Risk Tolerance: {risk_tolerance}

Output a JSON object with EXACTLY this structure:
{{
  "startup_name": "A catchy, memorable name",
  "tagline": "One sentence value proposition",
  "problem": "Specific problem being solved (2-3 sentences)",
  "solution": "How the startup solves it (2-3 sentences)",
  "target_market": "Specific customer segment",
  "market_size": "Estimated TAM/SAM/SOM",
  "unique_insight": "Why now? What's the unfair advantage?",
  "industry": "Industry category"
}}
"""


def market_validation_prompt(idea: dict) -> str:
    return f"""
You are a market validation agent. Analyze the following startup idea for market viability.

STARTUP IDEA:
{idea}

Output a JSON object with EXACTLY this structure:
{{
  "demand_signals": ["signal 1", "signal 2", "signal 3"],
  "customer_segments": [
    {{"segment": "name", "size": "estimate", "pain_level": "high/medium/low", "willingness_to_pay": "$/month"}}
  ],
  "existing_solutions": ["competitor 1", "competitor 2", "competitor 3"],
  "market_gap": "Specific gap this startup fills",
  "validation_methods": ["method 1", "method 2", "method 3"],
  "market_readiness": "early/growing/mature",
  "market_score": 0,
  "market_score_rationale": "Why this score (0-100)"
}}

Set market_score as an integer between 0 and 100.
"""


def risk_analysis_prompt(idea: dict, market: dict) -> str:
    return f"""
You are a startup risk analysis agent. Identify key risks for this startup.

STARTUP IDEA: {idea}
MARKET ANALYSIS: {market}

Output a JSON object with EXACTLY this structure:
{{
  "risks": [
    {{
      "category": "technical/market/regulatory/financial/team/competitive",
      "risk": "Description of the risk",
      "severity": "high/medium/low",
      "probability": "high/medium/low",
      "mitigation": "How to mitigate this risk"
    }}
  ],
  "biggest_threat": "The single biggest existential risk",
  "defensibility": "How defensible is this startup against competition?",
  "regulatory_concerns": "Any regulatory/legal issues to be aware of",
  "risk_score": 0,
  "risk_score_rationale": "Why this score (0-100, higher = riskier)"
}}

Provide at least 4 risks. Set risk_score as an integer between 0 and 100.
"""


def monetization_prompt(idea: dict, market: dict) -> str:
    return f"""
You are a monetization strategist agent. Design the revenue model for this startup.

STARTUP IDEA: {idea}
MARKET ANALYSIS: {market}

Output a JSON object with EXACTLY this structure:
{{
  "primary_model": "Main revenue model (SaaS/marketplace/freemium/etc)",
  "pricing_tiers": [
    {{"tier": "name", "price": "$X/month", "features": ["feature 1", "feature 2"], "target": "customer type"}}
  ],
  "revenue_streams": [
    {{"stream": "name", "description": "how it works", "estimated_share": "X% of revenue"}}
  ],
  "unit_economics": {{
    "estimated_cac": "$X",
    "estimated_ltv": "$X",
    "ltv_cac_ratio": "X:1",
    "payback_period": "X months"
  }},
  "path_to_first_dollar": "Exactly how to make the first $1000",
  "year_1_revenue_estimate": "$X - $Y range",
  "monetization_score": 0,
  "monetization_score_rationale": "Why this score (0-100)"
}}

Set monetization_score as an integer between 0 and 100.
"""


def mvp_architect_prompt(idea: dict, monetization: dict) -> str:
    return f"""
You are an MVP architect agent. Design the minimum viable product for this startup.

STARTUP IDEA: {idea}
MONETIZATION STRATEGY: {monetization}

Output a JSON object with EXACTLY this structure:
{{
  "mvp_description": "What the MVP does in plain language",
  "core_features": [
    {{"feature": "name", "description": "what it does", "priority": "must-have/nice-to-have", "effort": "low/medium/high"}}
  ],
  "tech_stack": {{
    "frontend": "technology",
    "backend": "technology",
    "database": "technology",
    "hosting": "technology",
    "key_integrations": ["integration 1", "integration 2"]
  }},
  "build_phases": [
    {{"phase": "Phase 1", "duration": "X weeks", "deliverable": "what gets built", "milestone": "success metric"}}
  ],
  "no_code_alternative": "Could this be built without code first? How?",
  "total_build_time": "X-Y weeks",
  "estimated_build_cost": "$X - $Y",
  "mvp_score": 0,
  "mvp_score_rationale": "Why this score (0-100)"
}}

Set mvp_score as an integer between 0 and 100.
"""


def investor_attack_prompt(idea: dict, market: dict, risk: dict, monetization: dict, mvp: dict) -> str:
    return f"""
You are an Investor Attack agent — you think like a skeptical, experienced VC partner who has seen 10,000 pitches.
Your job is to ruthlessly challenge this startup idea with the hardest questions.

STARTUP IDEA: {idea}
MARKET: {market}
RISKS: {risk}
MONETIZATION: {monetization}
MVP: {mvp}

Output a JSON object with EXACTLY this structure:
{{
  "killer_questions": [
    {{"question": "Hard investor question", "recommended_answer": "How the founder should answer this"}}
  ],
  "red_flags": ["red flag 1", "red flag 2", "red flag 3"],
  "green_flags": ["strength 1", "strength 2", "strength 3"],
  "fundability": "bootstrappable/angel-fundable/vc-fundable/not-fundable",
  "fundability_rationale": "Why this funding path",
  "suggested_investors": ["Type or name of ideal investors"],
  "pitch_hook": "One sentence to open a pitch with",
  "investor_score": 0,
  "investor_score_rationale": "Why this score (0-100)"
}}

Provide at least 5 killer questions. Set investor_score as an integer between 0 and 100.
"""
