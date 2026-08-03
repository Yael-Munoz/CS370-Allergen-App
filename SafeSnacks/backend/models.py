class ScanResult:
    def __init__(self, ingredient, matched_allergen, explanation, alternative):
        self._ingredient = ingredient
        self._matched_allergen = matched_allergen
        self._explanation = explanation
        self._alternative = alternative

    def get_ingredient(self):
        return self._ingredient

    def get_matched_allergen(self):
        return self._matched_allergen

    def get_explanation(self):
        return self._explanation

    def get_alternative(self):
        return self._alternative

    def to_dict(self):
        return {
            "ingredient": self._ingredient,
            "matched_allergen": self._matched_allergen,
            "explanation": self._explanation,
            "alternative": self._alternative,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            data.get("ingredient", ""),
            data.get("matched_allergen", ""),
            data.get("explanation", ""),
            data.get("alternative", ""),
        )


class ScanHistoryEntry:
    def __init__(self, input_text, results, timestamp):
        self._input_text = input_text
        self._results = results
        self._timestamp = timestamp

    def get_input_text(self):
        return self._input_text

    def get_results(self):
        return self._results

    def get_timestamp(self):
        return self._timestamp

    @classmethod
    def from_dict(cls, data):
        results = [ScanResult.from_dict(r) for r in data.get("results", [])]
        return cls(data.get("input_text", ""), results, data.get("timestamp", ""))


class AllergyProfile:
    def __init__(self, allergens=None):
        self._allergens = list(allergens) if allergens else []

    def add_allergen(self, name):
        if name not in self._allergens:
            self._allergens.append(name)

    def remove_allergen(self, name):
        if name in self._allergens:
            self._allergens.remove(name)

    def get_active_allergens(self):
        return list(self._allergens)


class User:
    def __init__(self, username, allergy_profile=None, history=None):
        self.username = username
        self.allergy_profile = allergy_profile or AllergyProfile()
        self.history = history or []

    @classmethod
    def register(cls, db, username, password):
        success, msg = db.create_user(username, password)
        if not success:
            return False, msg, None
        return True, msg, cls(username=username.strip().lower())

    @classmethod
    def login(cls, db, username, password):
        success, msg, user_doc = db.authenticate_user(username, password)
        if not success:
            return False, msg, None
        allergy_profile = AllergyProfile(user_doc.get("allergies", []))
        user = cls(username=user_doc.get("username", username), allergy_profile=allergy_profile)
        return True, msg, user

    def update_allergies(self, db):
        return db.save_allergies(self.username, self.allergy_profile.get_active_allergens())
