import json
from google import genai
from google.genai import types

import config


def scale_recipe(recipe_text, original_servings, target_servings):
    if not recipe_text.strip() or original_servings <= 0 or target_servings <= 0:
        return []

    prompt = (
        "You are a recipe-scaling assistant for a cooking app.\n"
        f"This recipe currently serves {original_servings}. Scale every ingredient "
        f"quantity so it serves {target_servings} instead.\n\n"
        f"Recipe:\n{recipe_text}\n\n"
        "Reply with a JSON array of strings, one per ingredient line, each showing "
        "the scaled quantity and ingredient (e.g. \"4 cups flour\"). Round to "
        "sensible cooking measurements. If a line has no quantity, keep it as-is."
    )

    client = genai.Client(api_key=config.GEMINI_API_KEY)

    response = client.models.generate_content(
        model="gemini-flash-latest",
        contents=prompt,
        config=types.GenerateContentConfig(response_mime_type="application/json"),
    )

    return json.loads(response.text)


def convert_measurements(recipe_text, target_system):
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

    client = genai.Client(api_key=config.GEMINI_API_KEY)

    response = client.models.generate_content(
        model="gemini-flash-latest",
        contents=prompt,
        config=types.GenerateContentConfig(response_mime_type="application/json"),
    )

    return json.loads(response.text)
