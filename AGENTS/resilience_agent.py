from AGENTS.review import prepare_review

ROLE = "resilience and continuity review"


def run(case: dict) -> dict:
    return prepare_review(ROLE, case)
