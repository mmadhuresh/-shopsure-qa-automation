from playwright.sync_api import expect

def test_product_list_is_visible(page):
    expect(page.get_by_role("heading", name="Featured products")).to_be_visible()
    expect(page.get_by_test_id("product-card")).to_have_count(2)

def test_add_product_updates_cart_count(page):
    page.get_by_role("button", name="Add to cart").first.click()
    expect(page.get_by_test_id("cart-count")).to_have_text("1")
    expect(page.locator("#cart-message")).to_have_text("Product added to cart.")
