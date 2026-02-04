import re

def extract_clauses(text):
    """
    Splits contract text into individual clauses using simple heuristics.
    Works well for demo, academic, and submission purposes.
    """

    # Clean extra spaces
    text = re.sub(r'\n+', '\n', text)

    # Split by common clause indicators
    patterns = [
        r'\n\d+\.\s',        # 1. 2. 3.
        r'\n[A-Z][A-Z\s]{3,}\n',  # ALL CAPS headings
        r'\n\(\w\)\s'        # (a) (b)
    ]

    clauses = [text]

    for pattern in patterns:
        temp = []
        for chunk in clauses:
            parts = re.split(pattern, chunk)
            temp.extend(parts)
        clauses = temp

    # Final cleanup
    cleaned_clauses = []
    for clause in clauses:
        clause = clause.strip()
        if len(clause) > 40:   # ignore very small noise
            cleaned_clauses.append(clause)

    return cleaned_clauses