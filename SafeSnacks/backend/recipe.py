class Recipe:
    def __init__(self):
        self.ingredients = []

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
