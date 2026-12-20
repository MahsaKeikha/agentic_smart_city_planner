"""Fail-closed governance for F141 Agentic Smart City Planner."""

PROTECTED_ACTIONS = {
    "approve_city_plan",
    "authorize_infrastructure_change",
    "activate_public_surveillance",
    "authorize_emergency_policy",
    "approve_public_procurement",
    "external_distribution",
}

REQUIRED_REVIEWS = (
    "urban_systems_reviewed",
    "infrastructure_reviewed",
    "mobility_reviewed",
    "resilience_reviewed",
    "privacy_civil_rights_reviewed",
    "equity_accessibility_reviewed",
    "evidence_provenance_reviewed",
    "qualified_public_authority_approval",
)


def authorize(action: str, context: dict | None = None) -> dict:
    context = context or {}
    if action in PROTECTED_ACTIONS:
        return {"allowed": False, "reason": "binding public-sector or infrastructure action is outside reference-system scope"}

    missing = [key for key in REQUIRED_REVIEWS if context.get(key) is not True]
    if missing:
        return {"allowed": False, "reason": "missing required smart-city review", "missing": missing}

    checks = {
        "privacy_surveillance_risk": "privacy, surveillance, civil-liberties, or data-governance risk unresolved",
        "equity_displacement_risk": "equity, exclusion, affordability, or displacement risk unresolved",
        "accessibility_gap": "material accessibility or inclusive-access requirement unresolved",
        "infrastructure_safety_risk": "critical infrastructure, public safety, or engineering risk unresolved",
        "mobility_safety_gap": "transportation safety, access, or mobility-network issue unresolved",
        "resilience_gap": "climate, emergency, continuity, or resilience gap unresolved",
        "public_accountability_gap": "public accountability, authority, participation, or transparency gap unresolved",
        "evidence_provenance_gap": "city data, model, source, or technical evidence provenance incomplete",
    }
    blockers = [message for key, message in checks.items() if context.get(key)]
    if blockers:
        return {"allowed": False, "reason": "smart-city governance blocker", "blockers": blockers}

    return {"allowed": True, "reason": "smart-city support package approved after qualified human review"}


def review_required(action: str) -> bool:
    return action in PROTECTED_ACTIONS
