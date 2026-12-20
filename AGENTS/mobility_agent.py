from AGENTS.review import prepare_review

ROLE = "mobility and access analysis"


def run(case: dict) -> dict:
    return prepare_review(ROLE, case)
