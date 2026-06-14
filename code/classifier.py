def classify_domain(issue: str, company: str) -> str:
    company_lower = company.strip().lower()
    if "hackerrank" in company_lower:
        return "HackerRank"
    if "claude" in company_lower:
        return "Claude"
    if "visa" in company_lower:
        return "Visa"
    
    issue_lower = issue.lower()
    if any(w in issue_lower for w in ["hackerrank", "assessment", "test", "recruiter", "candidate", "interview", "submission", "score", "hiring"]):
        return "HackerRank"
    if any(w in issue_lower for w in ["claude", "anthropic", "conversation", "ai model", "prompt"]):
        return "Claude"
    if any(w in issue_lower for w in ["visa", "card", "transaction", "merchant", "payment", "cheque"]):
        return "Visa"
    
    return "Unknown"


def classify_request_type(issue: str) -> str:
    issue_lower = issue.lower()
    
    if any(w in issue_lower for w in ["not working", "down", "broken", "error", "failing", "failed", "crash", "bug"]):
        return "bug"
    
    if any(w in issue_lower for w in ["refund", "billing", "payment", "charge", "invoice", "subscription", "money"]):
        return "product_issue"
    
    if any(w in issue_lower for w in ["feature", "add", "suggest", "would like", "can you add", "wish"]):
        return "feature_request"
    
    if any(w in issue_lower for w in ["what is", "how do", "how can", "help me understand", "explain", "where can"]):
        return "product_issue"
    
    if any(w in issue_lower for w in ["iron man", "actor", "movie", "thank you", "thanks", "hello", "hi there"]):
        return "invalid"
    
    return "product_issue"


def classify_product_area(issue: str, domain: str, retrieved_docs: list[dict]) -> str:
    if retrieved_docs:
        top_doc = retrieved_docs[0]
        path = top_doc.get("path", "")
        parts = path.replace("\\", "/").split("/")
        
        if domain == "HackerRank":
            for part in parts:
                if part in ["screen", "interviews", "integrations", "settings", "library", "skillup", "engage", "chakra"]:
                    return part
        elif domain == "Claude":
            for part in parts:
                if part in ["claude", "claude-api-and-console", "privacy-and-legal", "pro-and-max-plans", "team-and-enterprise-plans", "claude-code", "safeguards"]:
                    return part
        elif domain == "Visa":
            for part in parts:
                if part in ["support", "general_support", "travel_support"]:
                    return part

    issue_lower = issue.lower()
    if domain == "HackerRank":
        if any(w in issue_lower for w in ["test", "assessment", "candidate", "score", "invite"]):
            return "screen"
        if any(w in issue_lower for w in ["interview", "interviewer"]):
            return "interviews"
        if any(w in issue_lower for w in ["billing", "subscription", "payment"]):
            return "settings"
        return "general-help"
    elif domain == "Claude":
        if any(w in issue_lower for w in ["data", "privacy", "delete", "personal"]):
            return "privacy-and-legal"
        if any(w in issue_lower for w in ["api", "aws", "integration"]):
            return "claude-api-and-console"
        if any(w in issue_lower for w in ["team", "workspace", "access"]):
            return "team-and-enterprise-plans"
        return "claude"
    elif domain == "Visa":
        if any(w in issue_lower for w in ["stolen", "lost", "fraud", "dispute"]):
            return "general_support"
        return "general_support"
    
    return "general"