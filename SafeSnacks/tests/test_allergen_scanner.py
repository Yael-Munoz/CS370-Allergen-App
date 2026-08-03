from backend.allergen_scanner import AllergenScanner


def test_scan_ingredients_returns_scan_results(make_fake_client):
    fake = make_fake_client([
        {"ingredient": "milk", "matched_allergen": "Dairy",
         "explanation": "contains dairy", "alternative": "oat milk"},
    ])
    scanner = AllergenScanner(client=fake)

    results = scanner.scan_ingredients("milk, sugar", ["Dairy"])

    assert len(results) == 1
    assert results[0].get_ingredient() == "milk"
    assert results[0].get_alternative() == "oat milk"
    assert "Dairy" in fake.last_prompt


def test_scan_ingredients_empty_when_no_allergies_selected(make_fake_client):
    fake = make_fake_client([{"ingredient": "milk", "matched_allergen": "Dairy",
                                "explanation": "x", "alternative": "y"}])
    scanner = AllergenScanner(client=fake)

    results = scanner.scan_ingredients("milk, sugar", [])

    assert results == []
    assert fake.last_prompt is None  # short-circuited before calling Gemini


def test_scan_ingredients_empty_when_blank_text(make_fake_client):
    fake = make_fake_client([])
    scanner = AllergenScanner(client=fake)

    results = scanner.scan_ingredients("   ", ["Dairy"])

    assert results == []
    assert fake.last_prompt is None
