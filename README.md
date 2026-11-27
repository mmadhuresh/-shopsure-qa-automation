# ShopSure — E-Commerce UI Test Automation

A small beginner portfolio project demonstrating browser-based functional testing with **Python, Playwright and Pytest**.

## What's included
- A local demo e-commerce page.
- Valid and invalid login checks.
- Empty-field validation.
- Product-list visibility check.
- Add-to-cart interaction check.
- Pytest fixtures and GitHub Actions workflow.

## Demo credentials
- Username: `demo_user`
- Password: `ShopSure123`

These credentials are for this local demonstration only. Do not use real passwords.

## Run locally (Windows PowerShell)
1. Install Python 3.11 or newer.
2. Open PowerShell in this project folder.
3. Create and activate a virtual environment:

```powershell
py -m venv .venv
.venv\\Scripts\\Activate.ps1
```

4. Install dependencies and Chromium:

```powershell
python -m pip install -r requirements.txt
python -m playwright install chromium
```

5. Run the tests:

```powershell
pytest
```

## Project structure

```text
ShopSure/
├── app/index.html
├── tests/conftest.py
├── tests/test_login.py
├── tests/test_products_cart.py
├── .github/workflows/tests.yml
├── requirements.txt
├── pytest.ini
└── README.md
```

## Test coverage

| Area | Scenario |
|---|---|
| Authentication | Valid demo credentials |
| Authentication | Invalid password |
| Validation | Empty login fields |
| Products | Product list is visible |
| Cart | Add product updates cart count |

## Scope and limitations
This starter project demonstrates **UI functional automation only**. It does not yet contain a backend, REST API tests, Postman collection, Swagger, Selenium, load testing or security testing. Add these only after implementing and verifying them.

## Continuous integration
GitHub Actions installs Python dependencies and Chromium, then runs `pytest` on pushes and pull requests. Check the repository's **Actions** tab for the actual workflow result.

## Learning goal
Before discussing this project in an interview, be prepared to explain the Playwright page fixture, locators, assertions, each test scenario, and how to interpret a failed test. Update this README with your own changes and learning notes.
