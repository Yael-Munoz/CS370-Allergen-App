## 🎥 Project Demonstration

A walkthrough of SafeSnacks, a collaborative software
engineering project demonstrating personalized allergen
preferences, AI-powered recipe analysis, ingredient
alternatives, and scan history using Google's Gemini API.

**Disclaimer:** SafeSnacks is an educational project
and cannot guarantee that food is allergen-free.


https://github.com/user-attachments/assets/442a6615-dd55-434b-aaba-9632796ea706


# SafeSnacks

**Team Name:** SafeSnacks / CS 370 Team 1
**Project Name:** SafeSnacks
**Team Members:**
- Kensington Williams (willi919)
- Nathan Wexler (wexle007)
- Martin Yael Barraza Munoz (barra219)
- Oladipupo Akpan (akpan001)

GitHub Repo: [SafeSnacks App](https://github.com/Yael-Munoz/CS370-Allergen-App/tree/main/SafeSnacks)

## Description

SafeSnacks is a PySide6 desktop application that analyzes recipes and ingredient lists for
dietary allergens using the Google Gemini API. Users create an account, select the allergens
and dietary restrictions they care about, and paste in a recipe or ingredient list to scan.
The app flags anything that matches — including hidden derivatives (e.g. casein/whey for
dairy, albumin for eggs) — explains why it was flagged, and suggests a safe alternative. It
can also scale a recipe to a different serving size and convert measurements between Metric
and US Customary units, with allergy-aware substitutions carried through. Past scans are
saved per-account so they can be reloaded later.

**Features**
- **User Accounts** — registration and login backed by MongoDB, with bcrypt password hashing.
- **Allergy Profiles** — select and persist dietary restrictions (peanuts, dairy, gluten, etc.).
- **Ingredient Scanner** — uses Gemini to identify direct allergens, hidden derivatives, and
  suggested alternatives.
- **Recipe Scaling & Unit Conversion** — rescale a recipe to a new serving count and convert
  between Metric and US Customary measurements.
- **Scan History** — saves previous scans to the account for quick reloading.

## Tech Stack

| Layer            | Technology |
|-------------------|------------|
| UI                | Python 3, [PySide6](https://doc.qt.io/qtforpython/) (Qt for Python) |
| Backend / logic   | Plain Python classes (`backend/`) |
| Database          | MongoDB Atlas, accessed via `pymongo` |
| AI / allergen matching | Google Gemini API (`google-genai`) |
| Auth              | `bcrypt` password hashing |
| Testing           | `pytest`, `pytest-html` |

## Dependencies

All dependencies are pinned in `SafeSnacks/requirements.txt`:

- `PySide6` — desktop UI framework
- `pymongo` + `dnspython` — MongoDB Atlas driver (dnspython is required for the `mongodb+srv://` connection string)
- `bcrypt` — password hashing
- `certifi` — TLS root certificates for the MongoDB connection
- `google-genai` — Gemini API client
- `pytest` / `pytest-html` — unit test framework and HTML report generation

You'll also need, outside of `pip`:
- Python 3.10+
- A MongoDB Atlas cluster (or local MongoDB instance)
- A Google Gemini API key

## How to Build (from scratch)

```bash
# 1. Clone the repo
git clone https://github.com/Yael-Munoz/CS370-Allergen-App.git
cd CS370-Allergen-App/SafeSnacks

# 2. Create and activate a virtual environment
python3 -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure secrets
cp config.example.py config.py
# then edit config.py and fill in:
#   MONGO_URI = "your_mongodb_connection_string"
#   DB_NAME = "safesnacks_db"
#   GEMINI_API_KEY = "your_gemini_api_key"
```

`config.py` is gitignored on purpose — never commit real credentials. `config.example.py` is
the checked-in template showing the expected shape.

## How to Run the Application

From the `SafeSnacks/` directory, with the virtual environment activated and `config.py` set up:

```bash
python main.py
```

## How to Build/Run the Unit Tests

From the `SafeSnacks/` directory (same virtual environment as above):

```bash
pytest
```

The suite (22 tests, in `tests/`) covers the domain models (`User`, `AllergyProfile`,
`ScanResult`, `ScanHistoryEntry`), `AllergenScanner`, `RecipeScaler`, `Recipe`, and the
`DatabaseManager` persistence boundary. All tests run against in-memory fakes
(`FakeDB`, `FakeGeminiClient`, `FakeCollection`) — running the suite never touches the real
MongoDB Atlas cluster and never spends a real Gemini API call.

### Where the Unit Test outputs go (Test Report)

Running `pytest` automatically generates a self-contained HTML test report at:

```
SafeSnacks/test-reports/report.html
```

Open that file in a browser to see the full pass/fail breakdown per test. This directory is
gitignored (it's a generated artifact, regenerated on every run) — re-run `pytest` locally to
produce a fresh copy.
