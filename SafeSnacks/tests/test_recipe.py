from backend.Recipe import Recipe


def test_recipe_getters():
    recipe = Recipe("4 cups flour", 4, 8)

    assert recipe.get_ingredient_text() == "4 cups flour"
    assert recipe.get_original_servings() == 4
    assert recipe.get_target_servings() == 8
