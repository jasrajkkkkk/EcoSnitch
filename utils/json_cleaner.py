import json
import re

def clean_json(text):
    text = re.sub(r"```json|```", "", text).strip()
    return json.loads(text)