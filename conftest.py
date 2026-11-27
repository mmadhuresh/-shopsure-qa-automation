from pathlib import Path
import pytest
from playwright.sync_api import sync_playwright

APP_FILE = Path(__file__).resolve().parents[1] / "app" / "index.html"

@pytest.fixture
def page():
    # Each test gets a fresh browser page and isolated browser context.
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        test_page = context.new_page()
        test_page.goto(APP_FILE.as_uri())
        yield test_page
        context.close()
        browser.close()
