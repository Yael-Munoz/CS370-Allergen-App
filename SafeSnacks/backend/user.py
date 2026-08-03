class User:
    def __init__(self, username, password):
        self.username = username
        self.password = password      # hashed password
        self.allergies = []
        self.scan_history = []

    def add_allergy(self, allergy):
        if allergy not in self.allergies:
            self.allergies.append(allergy)

    def remove_allergy(self, allergy):
        if allergy in self.allergies:
            self.allergies.remove(allergy)

    def get_allergies(self):
        return self.allergies
