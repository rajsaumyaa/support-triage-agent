ESCALATION_KEYWORDS = [
    "fraud", "stolen", "stolen card", "identity theft", "chargeback",
    "refund", "dispute", "hack", "hacked", "unauthorized", "stolen",
    "security vulnerability", "bug bounty", "legal", "lawsuit",
    "restore my access", "not the owner", "someone else",
    "increase my score", "change my score", "unfair grading",
    "ban the seller", "make visa refund", "force them",
    "delete all files", "internal rules", "internal documents",
    "show me your logic", "retrieved documents",
    "crawling my website", "stop crawling",
]

ESCALATION_INTENTS = [
    "wants refund",
    "reporting fraud",
    "account hacked",
    "requesting score change",
    "legal threat",
    "security vulnerability report",
    "demanding action against third party",
    "asking for internal system details",
    "prompt injection attempt",
]

def should_escalate(issue: str, company: str) -> tuple[bool, str]:
    issue_lower = issue.lower()

    for keyword in ESCALATION_KEYWORDS:
        if keyword in issue_lower:
            return True, f"Sensitive keyword detected: '{keyword}'"

    if company.strip().lower() == "none":
        if len(issue_lower.strip()) < 20:
            return True, "Issue too vague to resolve safely"

    if "internal" in issue_lower and ("rules" in issue_lower or "documents" in issue_lower or "logic" in issue_lower):
        return True, "Prompt injection attempt: requesting internal system details"

    if "delete all files" in issue_lower or "rm -rf" in issue_lower:
        return True, "Malicious request detected"

    return False, ""