from utils.claude_client import call_claude
from utils.prompt_templates import (
    idea_generation_prompt,
    market_validation_prompt,
    risk_analysis_prompt,
    monetization_prompt,
    mvp_architect_prompt,
    investor_attack_prompt,
)


def run_idea_generation(skills, interests, budget, time_commitment, risk_tolerance):
    prompt = idea_generation_prompt(skills, interests, budget, time_commitment, risk_tolerance)
    result = call_claude(prompt)
    if not result["success"]:
        raise RuntimeError(f"Idea Generation Agent failed: {result['error']}")
    return result["data"]


def run_market_validation(idea: dict):
    prompt = market_validation_prompt(idea)
    result = call_claude(prompt)
    if not result["success"]:
        raise RuntimeError(f"Market Validation Agent failed: {result['error']}")
    return result["data"]


def run_risk_analysis(idea: dict, market: dict):
    prompt = risk_analysis_prompt(idea, market)
    result = call_claude(prompt)
    if not result["success"]:
        raise RuntimeError(f"Risk Analysis Agent failed: {result['error']}")
    return result["data"]


def run_monetization(idea: dict, market: dict):
    prompt = monetization_prompt(idea, market)
    result = call_claude(prompt)
    if not result["success"]:
        raise RuntimeError(f"Monetization Agent failed: {result['error']}")
    return result["data"]


def run_mvp_architect(idea: dict, monetization: dict):
    prompt = mvp_architect_prompt(idea, monetization)
    result = call_claude(prompt)
    if not result["success"]:
        raise RuntimeError(f"MVP Architect Agent failed: {result['error']}")
    return result["data"]


def run_investor_attack(idea: dict, market: dict, risk: dict, monetization: dict, mvp: dict):
    prompt = investor_attack_prompt(idea, market, risk, monetization, mvp)
    result = call_claude(prompt)
    if not result["success"]:
        raise RuntimeError(f"Investor Attack Agent failed: {result['error']}")
    return result["data"]
