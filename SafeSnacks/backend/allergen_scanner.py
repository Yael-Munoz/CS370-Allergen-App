import json
from google import genai
from google.genai import types

import config


def scan_ingredients(ingredient_text, allergies):
    if not allergies or not ingredient_text.strip():
        return []

    prompt = (
        "You are an allergen-checking assistant for a food safety app.\n"
        f"The user is allergic to: {', '.join(allergies)}.\n\n"
        "Look at this ingredient list and find anything that matches, or could "
        "contain, any of the user's allergens - including hidden names or "
        "derivatives (e.g. casein/whey for dairy, albumin for eggs).\n\n"
        f"Ingredients:\n{ingredient_text}\n\n"
        "Reply with a JSON array. Each item should have these fields: "
        "\"ingredient\", \"matched_allergen\", \"explanation\", \"alternative\". "
        "If nothing matches, reply with an empty array []."
    )

    client = genai.Client(api_key=config.GEMINI_API_KEY)

    response = client.models.generate_content(
        model="gemini-flash-latest",
        contents=prompt,
        config=types.GenerateContentConfig(response_mime_type="application/json"),
    )

    return json.loads(response.text)
