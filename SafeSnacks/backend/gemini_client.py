from google import genai
from google.genai import types

import config


class GeminiClient:
    def __init__(self, api_key=None):
        self.api_key = api_key or config.GEMINI_API_KEY
        self._client = genai.Client(api_key=self.api_key)

    def generate_content(self, prompt):
        response = self._client.models.generate_content(
            model="gemini-flash-latest",
            contents=prompt,
            config=types.GenerateContentConfig(response_mime_type="application/json"),
        )
        return response.text
