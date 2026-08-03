class Recipe:
    def __init__(self, ingredient_text, original_servings, target_servings):
        self.ingredients = self._parse_ingredients(ingredient_text)
        self._original_servings = original_servings
        self._target_servings = target_servings

    @staticmethod
    def _parse_ingredients(ingredient_text):
        return [line.strip() for line in ingredient_text.splitlines() if line.strip()]

    def add_ingredient(self, ingredient):
        ingredient = ingredient.strip()
        if ingredient and ingredient not in self.ingredients:
            self.ingredients.append(ingredient)

    def remove_ingredient(self, ingredient):
        if ingredient in self.ingredients:
            self.ingredients.remove(ingredient)

    def get_ingredients(self):
        return list(self.ingredients)

    def get_ingredient_text(self):
        return "\n".join(self.ingredients)

    def get_original_servings(self):
        return self._original_servings

    def get_target_servings(self):
        return self._target_servings
