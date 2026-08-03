from backend.Recipe import Recipe


def test_recipe_getters():
    recipe = Recipe("4 cups flour", 4, 8)

    assert recipe.get_ingredient_text() == "4 cups flour"
    assert recipe.get_original_servings() == 4
    assert recipe.get_target_servings() == 8


def test_recipe_parses_multiline_ingredient_text():
    recipe = Recipe("4 cups flour\n2 eggs\n1 cup milk", 4, 4)

    assert recipe.get_ingredients() == ["4 cups flour", "2 eggs", "1 cup milk"]


def test_recipe_parse_skips_blank_lines():
    recipe = Recipe("4 cups flour\n\n2 eggs\n   \n1 cup milk", 4, 4)

    assert recipe.get_ingredients() == ["4 cups flour", "2 eggs", "1 cup milk"]


def test_recipe_add_ingredient():
    recipe = Recipe("4 cups flour", 4, 4)

    recipe.add_ingredient("2 eggs")

    assert recipe.get_ingredients() == ["4 cups flour", "2 eggs"]
    assert recipe.get_ingredient_text() == "4 cups flour\n2 eggs"


def test_recipe_add_ingredient_no_duplicates():
    recipe = Recipe("4 cups flour", 4, 4)

    recipe.add_ingredient("4 cups flour")

    assert recipe.get_ingredients() == ["4 cups flour"]


def test_recipe_add_ingredient_ignores_blank_input():
    recipe = Recipe("4 cups flour", 4, 4)

    recipe.add_ingredient("   ")

    assert recipe.get_ingredients() == ["4 cups flour"]


def test_recipe_remove_ingredient():
    recipe = Recipe("4 cups flour\n2 eggs", 4, 4)

    recipe.remove_ingredient("2 eggs")

    assert recipe.get_ingredients() == ["4 cups flour"]
    assert recipe.get_ingredient_text() == "4 cups flour"


def test_recipe_remove_ingredient_not_in_list_is_a_no_op():
    recipe = Recipe("4 cups flour", 4, 4)

    recipe.remove_ingredient("2 eggs")

    assert recipe.get_ingredients() == ["4 cups flour"]


def test_recipe_get_ingredients_returns_a_copy():
    recipe = Recipe("4 cups flour", 4, 4)

    ingredients = recipe.get_ingredients()
    ingredients.append("2 eggs")

    assert recipe.get_ingredients() == ["4 cups flour"]
