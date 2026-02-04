import re

HIGH_RISK_KEYWORDS = [
    "terminate immediately",
    "without notice",
    "unlimited liability",
    "indemnify",
    "penalty",
    "lawsuit"
]

MEDIUM_RISK_KEYWORDS = [
    "termination",
    "liability",
    "breach",
    "damages",
    "confidential",
    "governing law"
]

def analyze_risk(clauses):
    """
    Analyzes clauses and classifies them into High / Medium / Low risk.
    """

    results = []
    high = 0
    medium = 0
    low = 0

    for clause in clauses:
        clause_lower = clause.lower()

        if any(word in clause_lower for word in HIGH_RISK_KEYWORDS):
            risk = "High"
            high += 1
        elif any(word in clause_lower for word in MEDIUM_RISK_KEYWORDS):
            risk = "Medium"
            medium += 1
        else:
            risk = "Low"
            low += 1

        results.append({
            "clause": clause,
            "risk": risk
        })

    summary = {
        "High Risk Clauses": high,
        "Medium Risk Clauses": medium,
        "Low Risk Clauses": low
    }

    return {
        "summary": summary,
        "details": results
    }