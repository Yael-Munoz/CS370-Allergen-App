import bcrypt
import certifi
from datetime import datetime, timezone
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure, DuplicateKeyError
import config
from backend.models import ScanHistoryEntry

class DatabaseManager:
    def __init__(self):
        try:
            self.client = MongoClient(config.MONGO_URI, tlsCAFile=certifi.where())
            self.db = self.client[config.DB_NAME]
            self.users = self.db["users"]
            self.users.create_index("username", unique=True)
        except ConnectionFailure as e:
            print(f"Database connection error: {e}")

    def create_user(self, username, password):
        salt = bcrypt.gensalt()
        hashed_password = bcrypt.hashpw(password.encode('utf-8'), salt)

        user_doc = {
            "username": username.strip().lower(),
            "password": hashed_password,
            "allergies": [],
            "history": []
        }

        try:
            self.users.insert_one(user_doc)
            return True, "Account created successfully."
        except DuplicateKeyError:
            return False, "Username already exists."
        except Exception as e:
            return False, f"Error: {str(e)}"

    def authenticate_user(self, username, password):
        user = self.users.find_one({"username": username.strip().lower()})
        if not user:
            return False, "User not found.", None

        if bcrypt.checkpw(password.encode('utf-8'), user["password"]):
            return True, "Login successful.", user
        else:
            return False, "Invalid password.", None

    def save_allergies(self, username, allergies_list):
        try:
            self.users.update_one(
                {"username": username.strip().lower()},
                {"$set": {"allergies": allergies_list}}
            )
            return True
        except Exception as e:
            print(f"Error saving allergies: {e}")
            return False

    def save_scan(self, username, input_text, scan_results):
        try:
            scan_entry = {
                "input_text": input_text,
                "results": [result.to_dict() for result in scan_results],
                "timestamp": datetime.now(timezone.utc).strftime("%b %d, %H:%M")
            }
            # Save scan and keep the most recent 20 entries
            self.users.update_one(
                {"username": username.strip().lower()},
                {"$push": {"history": {"$each": [scan_entry], "$position": 0, "$slice": 20}}}
            )
            return True
        except Exception as e:
            print(f"Error saving scan: {e}")
            return False

    def get_user_history(self, username):
        try:
            user = self.users.find_one({"username": username.strip().lower()}, {"history": 1})
            if user and "history" in user:
                return [ScanHistoryEntry.from_dict(entry) for entry in user["history"]]
            return []
        except Exception as e:
            print(f"Error retrieving history: {e}")
            return []