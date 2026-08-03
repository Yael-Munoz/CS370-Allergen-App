from backend.models import AllergyProfile, ScanHistoryEntry, ScanResult, User


def test_allergy_profile_add_allergen():
    profile = AllergyProfile()
    profile.add_allergen("Peanuts")
    assert profile.get_active_allergens() == ["Peanuts"]


def test_allergy_profile_add_allergen_no_duplicates():
    profile = AllergyProfile(["Peanuts"])
    profile.add_allergen("Peanuts")
    assert profile.get_active_allergens() == ["Peanuts"]


def test_allergy_profile_remove_allergen():
    profile = AllergyProfile(["Peanuts", "Dairy"])
    profile.remove_allergen("Peanuts")
    assert profile.get_active_allergens() == ["Dairy"]


def test_scan_result_to_dict_from_dict_roundtrip():
    result = ScanResult("peanut oil", "Peanuts", "derived from peanuts", "sunflower oil")
    restored = ScanResult.from_dict(result.to_dict())
    assert restored.get_ingredient() == "peanut oil"
    assert restored.get_matched_allergen() == "Peanuts"
    assert restored.get_explanation() == "derived from peanuts"
    assert restored.get_alternative() == "sunflower oil"


def test_scan_history_entry_from_dict():
    data = {
        "input_text": "pad thai",
        "results": [{"ingredient": "peanuts", "matched_allergen": "Peanuts",
                      "explanation": "direct match", "alternative": "sunflower seeds"}],
        "timestamp": "Aug 02, 10:00",
    }
    entry = ScanHistoryEntry.from_dict(data)
    assert entry.get_input_text() == "pad thai"
    assert entry.get_timestamp() == "Aug 02, 10:00"
    assert entry.get_results()[0].get_alternative() == "sunflower seeds"


def test_user_register_success(fake_db):
    success, msg, user = User.register(fake_db, "TestUser", "pw")
    assert success, msg
    assert user.username == "testuser"
    assert user.allergy_profile.get_active_allergens() == []


def test_user_register_duplicate_fails(fake_db):
    User.register(fake_db, "testuser", "pw")
    success, msg, user = User.register(fake_db, "testuser", "pw")
    assert not success
    assert user is None
    assert msg == "Username already exists."


def test_user_login_success(fake_db):
    User.register(fake_db, "testuser", "pw")
    success, msg, user = User.login(fake_db, "testuser", "pw")
    assert success, msg
    assert user.username == "testuser"


def test_user_login_unknown_user_fails(fake_db):
    success, msg, user = User.login(fake_db, "nobody", "pw")
    assert not success
    assert user is None
    assert msg == "User not found."


def test_user_update_allergies_persists_to_db(fake_db):
    User.register(fake_db, "testuser", "pw")
    _, _, user = User.login(fake_db, "testuser", "pw")

    user.allergy_profile.add_allergen("Peanuts")
    user.allergy_profile.add_allergen("Dairy")
    user.update_allergies(fake_db)

    assert fake_db.store["testuser"]["allergies"] == ["Peanuts", "Dairy"]
