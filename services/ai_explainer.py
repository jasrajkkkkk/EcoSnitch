# services/ai_explainer.py

def get_explanation(product, score, reasons):
    return f"This product has a score of {score}. " + " ".join(reasons)