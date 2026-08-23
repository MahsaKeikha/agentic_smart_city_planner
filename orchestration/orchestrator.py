from AGENTS import governance_agent, infrastructure_agent, mobility_agent, resilience_agent, urban_systems_agent
from safety.policy import authorize


def run(case: dict) -> dict:
    result = {
        "urban_systems": urban_systems_agent.run(case),
        "infrastructure": infrastructure_agent.run(case),
        "mobility": mobility_agent.run(case),
        "resilience": resilience_agent.run(case),
        "governance": governance_agent.run(case),
    }
    gate = authorize("release_support_package", case.get("governance_context", {}))
    result["governance_gate"] = gate
    result["released"] = gate["allowed"]
    return result
