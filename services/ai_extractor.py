# services/ai_extractor.py

import json
import re
from groq import Groq
from config import GROQ_API_KEY, GROQ_MODEL  # Make sure GROQ_MODEL = "llama3-13b-8k" or another supported model

client = Groq(api_key=GROQ_API_KEY)


def safe_json_parse(text: str) -> dict:
    """
    Extract the first {...} JSON block from AI output.
    Handles extra text, newlines, or formatting issues.
    """
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if not match:
        raise ValueError("No JSON found in AI response")
    return json.loads(match.group())


def extract_product_data(product_name: str) -> dict:
    """
    Extract all harmful ingredients and packaging type from a cosmetic product
    using Groq LLM. Returns a dict with keys: ingredients, packaging, source.
    """

    prompt = f"""
    You are a sustainability assistant.

    Extract **all harmful ingredients** and the **packaging type** for a cosmetic product.

    Return ONLY valid JSON with these keys:
    - ingredients: list of harmful ingredients (if none, return empty list)
    - packaging: one of "plastic", "glass", "metal", "paper"

    Product: "{product_name}"

    Example of correct JSON:
    {{
        "ingredients": ["paraben", "sulfate", "fragrance"],
        "packaging": "plastic"
    }}

    Do not include any text outside JSON. Make sure the list of ingredients is complete.
    """

    from config import GROQ_API_KEY, GROQ_MODEL

    response = client.chat.completions.create(
    model=GROQ_MODEL,
    messages=[{"role": "user", "content": prompt}],
    temperature=0.3
)
    content = response.choices[0].message.content

    # Parse JSON safely
    data = safe_json_parse(content)

    # Ensure keys exist
    data.setdefault("ingredients", [])
    data.setdefault("packaging", "unknown")
    data["source"] = "ai"

    return data