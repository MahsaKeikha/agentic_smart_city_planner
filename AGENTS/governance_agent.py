from AGENTS.review import prepare_review

ROLE = "governance and human approval"


def run(case: dict) -> dict:
    return prepare_review(ROLE, case)
