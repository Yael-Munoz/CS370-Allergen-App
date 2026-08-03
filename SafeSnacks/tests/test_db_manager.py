from backend.db_manager import DatabaseManager
from backend.models import ScanResult


class FakeCollection:
    """Minimal stand-in for a pymongo Collection, just enough for save_scan/get_user_history."""

    def __init__(self):
        self.docs = {}

    def update_one(self, query, update):
        username = query["username"]
        doc = self.docs.setdefault(username, {"history": []})
        push = update["$push"]["history"]
        doc["history"] = (push["$each"] + doc["history"])[: push["$slice"]]

    def find_one(self, query, projection=None):
        username = query["username"]
        doc = self.docs.get(username)
        if doc is None:
            return None
        return {"history": doc["history"]}


def make_manager():
    manager = DatabaseManager.__new__(DatabaseManager)  # skip __init__, no real Mongo connection
    manager.users = FakeCollection()
    return manager


def test_save_scan_serializes_scan_results_to_dicts():
    manager = make_manager()
    results = [ScanResult("milk", "Dairy", "contains dairy", "oat milk")]

    ok = manager.save_scan("testuser", "milk, sugar", results)

    assert ok
    stored = manager.users.docs["testuser"]["history"][0]
    assert stored["results"] == [{"ingredient": "milk", "matched_allergen": "Dairy",
                                    "explanation": "contains dairy", "alternative": "oat milk"}]
    assert stored["input_text"] == "milk, sugar"


def test_get_user_history_returns_scan_history_entries():
    manager = make_manager()
    manager.save_scan("testuser", "milk, sugar",
                       [ScanResult("milk", "Dairy", "contains dairy", "oat milk")])

    history = manager.get_user_history("testuser")

    assert len(history) == 1
    assert history[0].get_input_text() == "milk, sugar"
    assert history[0].get_results()[0].get_matched_allergen() == "Dairy"


def test_get_user_history_unknown_user_returns_empty_list():
    manager = make_manager()

    assert manager.get_user_history("nobody") == []
