from AGENTS.review import prepare_review

ROLE = "infrastructure assessment"


def run(case: dict) -> dict:
    return prepare_review(ROLE, case)
