# CS370-Allergen-App

GITHUB REPO LINK: [SafeSnacks App]([https://github.com/Yael-Munoz/CS370-Allergen-App](https://github.com/Yael-Munoz/CS370-Allergen-App/tree/main/SafeSnacks))

SafeSnacks

SafeSnacks is a PySide6 desktop application that analyzes recipes and ingredient lists for dietary allergens using the Google Gemini API.

Features

User Accounts: Secure registration and login using MongoDB and bcrypt.

Allergy Profiles: Select and save dietary restrictions (e.g., peanuts, dairy, gluten).

Ingredient Scanner: Uses Gemini AI to identify direct allergens, hidden derivatives, and suggested alternatives.

Scan History: Saves previous recipe checks to your account for easy reloading.

Prerequisites

Python 3.10 or higher

MongoDB Atlas cluster (or local MongoDB database)

Google Gemini API key

Setup & Installation

Install dependencies:

pip install -r requirements.txt


Set up configuration:
Copy or rename config.example.py to config.py and add your database URI and API key:

MONGO_URI = "your_mongodb_connection_string"
DB_NAME = "safesnacks_db"
GEMINI_API_KEY = "your_gemini_api_key"


Launch the app:

python main.py

