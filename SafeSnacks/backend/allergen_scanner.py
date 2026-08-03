import json

from backend.gemini_client import GeminiClient
from backend.models import ScanResult


class AllergenScanner:
    def __init__(self, client=None):
        self.client = client or GeminiClient()

    def scan_ingredients(self, ingredient_text, allergies):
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

        raw_items = json.loads(self.client.generate_content(prompt))
        return [ScanResult.from_dict(item) for item in raw_items]
