import json

from backend.gemini_client import GeminiClient


class RecipeScaler:
    def __init__(self, client=None):
        self.client = client or GeminiClient()

    def scale_recipe(self, recipe_text, original_servings, target_servings, allergies=None):
        if not recipe_text.strip() or original_servings <= 0 or target_servings <= 0:
            return []

        allergy_instruction = ""
        if allergies:
            allergy_instruction = (
                f"\nThe user is allergic to: {', '.join(allergies)}. Replace any "
                "ingredient that matches, or could contain, one of these allergens "
                "- including hidden names or derivatives (e.g. casein/whey/parmesan "
                "for dairy, albumin for eggs) - with a safe alternative that plays "
                "the same role in the recipe.\n"
            )

        prompt = (
            "You are a recipe-scaling assistant for a cooking app.\n"
            f"This recipe currently serves {original_servings}. Scale every ingredient "
            f"quantity so it serves {target_servings} instead."
            f"{allergy_instruction}\n"
            f"Recipe:\n{recipe_text}\n\n"
            "Reply with a JSON array of strings, one per ingredient line, each showing "
            "the scaled quantity and ingredient (e.g. \"4 cups flour\"). Round to "
            "sensible cooking measurements. If a line has no quantity, keep it as-is."
        )

        return json.loads(self.client.generate_content(prompt))

    def convert_measurements(self, recipe_text, target_system):
        if not recipe_text.strip():
            return []

        prompt = (
            "You are a cooking measurement conversion assistant.\n"
            f"Convert every ingredient quantity in this recipe to {target_system} "
            "units (e.g. Metric means grams, milliliters, and Celsius; US Customary "
            "means cups, ounces, pounds, and Fahrenheit).\n\n"
            f"Recipe:\n{recipe_text}\n\n"
            "Reply with a JSON array of strings, one per ingredient line, each showing "
            "the converted quantity and ingredient (e.g. \"250 g flour\"). Round to "
            "sensible cooking measurements. If a line has no quantity, keep it as-is."
        )

        return json.loads(self.client.generate_content(prompt))
