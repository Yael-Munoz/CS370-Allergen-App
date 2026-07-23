class Recipe:
    def __init__(self):
        self.ingredients = []

    def enter_recipe(self):
        print("Paste your recipe ingredients below.")
        print("Type 'done' when you are finished.\n")

        while True:
            ingredient = input("> ")

            if ingredient.lower() == "done":
                break

            self.ingredients.append(ingredient)

    def display_recipe(self):
        print("\nRecipe Ingredients:")
        for ingredient in self.ingredients:
            print("-", ingredient)


# Example Usage
recipe = Recipe()

recipe.enter_recipe()
recipe.display_recipe()
