from flask import Flask, render_template, request
from services.scoring import calculate_score
from services.ai_explainer import get_explanation
from services.ai_extractor import extract_product_data
from models.product_data import get_product, save_product

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    result = None

    if request.method == "POST":
        product_name = request.form["product"]

        # Step 1: Check DB
        product = get_product(product_name)

        # Step 2: If not found → call AI
        if not product:
            product = extract_product_data(product_name)
            save_product(product_name, product)

        # Step 3: Score + Explain
        score, reasons = calculate_score(product)
        explanation = get_explanation(product, score, reasons)

        result = {
            "name": product_name,
            "score": score,
            "reasons": reasons,
            "explanation": explanation
        }

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)