# services/scoring.py

def calculate_score(product):
    score = 100
    reasons = []
    chem = []

    # Packaging impact
    if product.get("packaging") == "plastic":
        score -= 30
        reasons.append("Packaging type: plastic ")
    elif product.get("packaging") == "glass":
        score += 10
        reasons.append("Packaging type: Eco friendly Glass")

    # Ingredient impact
    for ingr in product.get("ingredients", []):
        score -=8
        chem.append(ingr)

    if chem:
        reasons.append("Contains harmful chemicals: " + ", ".join(chem))
    else:
        reasons.append("Contains no harmful chemicals" )
    # Cap score
    score = max(0, min(score, 100))

    return score, reasons