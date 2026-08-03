from backend.recipe_scaler import RecipeScaler


def test_scale_recipe_returns_lines(make_fake_client):
    fake = make_fake_client(["8 cups flour"])
    scaler = RecipeScaler(client=fake)

    lines = scaler.scale_recipe("4 cups flour", 4, 8, [])

    assert lines == ["8 cups flour"]
    assert "serves 4" in fake.last_prompt
    assert "serves 8" in fake.last_prompt


def test_scale_recipe_includes_allergy_instruction_when_present(make_fake_client):
    fake = make_fake_client(["8 cups oat flour"])
    scaler = RecipeScaler(client=fake)

    scaler.scale_recipe("4 cups flour", 4, 8, ["Gluten"])

    assert "Gluten" in fake.last_prompt


def test_scale_recipe_invalid_servings_returns_empty(make_fake_client):
    fake = make_fake_client(["should not be used"])
    scaler = RecipeScaler(client=fake)

    lines = scaler.scale_recipe("4 cups flour", 0, 8, [])

    assert lines == []
    assert fake.last_prompt is None


def test_convert_measurements_returns_lines(make_fake_client):
    fake = make_fake_client(["250 g flour"])
    scaler = RecipeScaler(client=fake)

    lines = scaler.convert_measurements("2 cups flour", "Metric")

    assert lines == ["250 g flour"]
    assert "Metric" in fake.last_prompt


def test_convert_measurements_empty_when_blank_text(make_fake_client):
    fake = make_fake_client([])
    scaler = RecipeScaler(client=fake)

    lines = scaler.convert_measurements("", "Metric")

    assert lines == []
    assert fake.last_prompt is None
