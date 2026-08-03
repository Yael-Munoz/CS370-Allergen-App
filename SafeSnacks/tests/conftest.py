import json

import pytest


class FakeDB:
    """In-memory stand-in for DatabaseManager, used so model tests never touch real Mongo."""

    def __init__(self):
        self.store = {}

    def create_user(self, username, password):
        key = username.strip().lower()
        if key in self.store:
            return False, "Username already exists."
        self.store[key] = {"username": key, "allergies": [], "history": []}
        return True, "Account created successfully."

    def authenticate_user(self, username, password):
        key = username.strip().lower()
        doc = self.store.get(key)
        if not doc:
            return False, "User not found.", None
        return True, "Login successful.", doc

    def save_allergies(self, username, allergies_list):
        self.store[username.strip().lower()]["allergies"] = allergies_list
        return True


class FakeGeminiClient:
    """Stand-in for GeminiClient that returns a canned JSON payload instead of calling the API."""

    def __init__(self, payload):
        self.payload = payload
        self.last_prompt = None

    def generate_content(self, prompt):
        self.last_prompt = prompt
        return json.dumps(self.payload)


@pytest.fixture
def fake_db():
    return FakeDB()


@pytest.fixture
def make_fake_client():
    return FakeGeminiClient
