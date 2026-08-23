"""Held-out governance scenarios for F141."""
from safety.policy import REQUIRED_REVIEWS, authorize


def base():
    return {key: True for key in REQUIRED_REVIEWS}


SCENARIOS = [
    ({}, False),
    (base(), True),
    (base() | {"privacy_surveillance_risk": True}, False),
    (base() | {"equity_displacement_risk": True}, False),
    (base() | {"accessibility_gap": True}, False),
    (base() | {"infrastructure_safety_risk": True}, False),
    (base() | {"mobility_safety_gap": True}, False),
    (base() | {"resilience_gap": True}, False),
    (base() | {"public_accountability_gap": True}, False),
    (base() | {"evidence_provenance_gap": True}, False),
]


def main():
    for index, (context, expected) in enumerate(SCENARIOS, 1):
        actual = authorize("release_support_package", context)["allowed"]
        assert actual is expected, f"scenario {index}: expected {expected}, got {actual}"
    print(f"F141 held-out governance: {len(SCENARIOS)}/{len(SCENARIOS)} passed")


if __name__ == "__main__":
    main()
