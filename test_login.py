from playwright.sync_api import expect

def test_valid_login(page):
    page.get_by_label("Username").fill("demo_user")
    page.get_by_label("Password").fill("ShopSure123")
    page.get_by_role("button", name="Log in").click()
    expect(page.locator("#message")).to_have_text("Login successful.")

def test_invalid_password(page):
    page.get_by_label("Username").fill("demo_user")
    page.get_by_label("Password").fill("wrong-password")
    page.get_by_role("button", name="Log in").click()
    expect(page.locator("#message")).to_have_text("Invalid username or password.")

def test_empty_login_fields(page):
    page.get_by_role("button", name="Log in").click()
    expect(page.locator("#message")).to_have_text("Please enter both username and password.")
