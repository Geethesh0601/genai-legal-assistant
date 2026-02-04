def explain_clause(risk_level, reason, clause_text):
    """
    Converts legal risk into plain-English business explanation
    """

    explanations = {
        "arbitration": (
            "This clause requires disputes to be resolved through arbitration instead of court. "
            "Arbitration can be expensive and may limit your right to appeal."
        ),
        "jurisdiction": (
            "This clause fixes the court location for disputes. "
            "If the location is far from your business, it may increase legal costs."
        ),
        "termination": (
            "This clause allows termination of the contract. "
            "If termination rights are one-sided, your business could lose stability."
        ),
        "intellectual property": (
            "This clause deals with ownership of work or ideas created under the contract. "
            "You may lose rights to your own work if ownership is fully assigned."
        ),
        "exclusive": (
            "This clause restricts you to a specific court or relationship. "
            "Exclusivity can limit flexibility and bargaining power."
        )
    }

    explanation_text = "This clause may create legal or business risk."

    for keyword, explanation in explanations.items():
        if keyword in reason.lower():
            explanation_text = explanation
            break

    return {
        "risk": risk_level,
        "issue": reason,
        "explanation": explanation_text,
        "clause": clause_text
    }