class Recipe:
    def __init__(self, ingredient_text, original_servings, target_servings):
        self._ingredient_text = ingredient_text
        self._original_servings = original_servings
        self._target_servings = target_servings

    def add_ingredient(self, ingredient):
        self.ingredients.append(ingredient)

    def remove_ingredient(self, ingredient):
        if ingredient in self.ingredients:
            self.ingredients.remove(ingredient)

    def get_ingredients(self):
        return self.ingredients

    def display_recipe(self):
        print("\nRecipe Ingredients:")
        for ingredient in self.ingredients:
            print(" ", ingredient)
    def get_ingredient_text(self):
        return self._ingredient_text

    def get_original_servings(self):
        return self._original_servings

    def get_target_servings(self):
        return self._target_servings
