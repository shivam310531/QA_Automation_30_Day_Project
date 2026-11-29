import pytest
from playwright.sync_api import sync_playwright

@pytest.mark.parametrize("username, password, expected", [
    ("standard_user", "secret_sauce", "success"),
    ("locked_out_user", "secret_sauce", "locked"),
    ("standard_user", "wrong_password", "invalid"),
    ("", "secret_sauce", "username_blank"),
    ("standard_user", "", "password_blank"),
    ("", "", "both_blank")
])

def test_valid_login(username, password, expected):
    with sync_playwright() as p:

        browser = p.chromium.launch(
            channel="msedge",
            headless=False
        )

        page = browser.new_page()
        page.goto("https://www.saucedemo.com/")

        page.get_by_role("textbox", name="Username").fill(username)
        page.get_by_role("textbox", name="Password").fill(password)
        page.get_by_role("button", name="Login").click()

        if expected == "success":
            page.get_by_text("Products", exact=True).wait_for(state="visible")
            assert page.get_by_text("Products", exact=True).is_visible()

        elif expected == "locked":
            assert page.locator("[data-test='error']").is_visible()
            assert "locked out" in page.locator("[data-test='error']").inner_text().lower()

        else:
            assert page.locator("[data-test='error']").is_visible()

        print(f"Test case: {expected} completed")

        browser.close()

def test_add_to_cart():
    with sync_playwright() as p:

        browser = p.chromium.launch(
                channel="msedge",
                headless=False
        )

        page = browser.new_page()
        page.goto("https://www.saucedemo.com/")

        page.get_by_role("textbox", name="Username").fill("standard_user")
        page.get_by_role("textbox", name="Password").fill("secret_sauce")
        page.get_by_role("button", name="Login").click()
        page.get_by_text("Products", exact=True).wait_for(state="visible")
        assert page.get_by_text("Products", exact=True).is_visible()

        product = page.locator("[data-test='inventory-item']").filter(has_text="Sauce Labs Backpack")

        assert product.count() == 1

        product_name = product.locator("[data-test='inventory-item-name']").inner_text()
        product_price = product.locator("[data-test='inventory-item-price']").inner_text()

        assert product_name == "Sauce Labs Backpack"
        print("Product:", product_name)
        print("Price:", product_price)



        page.locator("[data-test='add-to-cart-sauce-labs-backpack']").click()
        page.locator("[data-test='shopping-cart-link']").click()

        cart_badge = page.locator("[data-test='shopping-cart-badge']")
        assert cart_badge.inner_text() == "1"

        cart_product = page.locator("[data-test='inventory-item']")

        assert cart_product.count() == 1
        assert cart_product.locator("[data-test='inventory-item-name']").inner_text() == product_name
        assert cart_product.locator("[data-test='inventory-item-price']").inner_text() == product_price
        page.get_by_text("Sauce Labs Backpack", exact=True).wait_for(state="visible")

        assert page.get_by_text("Sauce Labs Backpack", exact=True).is_visible()

        page.get_by_role("button", name="checkout").click()


        page.locator("[data-test='firstName']").fill("Shivam")
        page.locator("[data-test='lastName']").fill("Sharma")
        page.locator("[data-test='postalCode']").fill("122001")
        page.get_by_role("button", name="continue").click()
        page.get_by_text("Checkout: Overview", exact=True).wait_for(state="visible")


        assert page.get_by_text("Checkout: Overview", exact=True).is_visible()
        overview_price=page.locator("[data-test='inventory-item-price']").inner_text()

        assert overview_price==product_price

        item_total=page.locator("[data-test='subtotal-label']").inner_text()
        print("Checkout subtotal:", item_total)

        page.get_by_role("button", name="finish").click()
        page.get_by_text("Checkout: Complete!", exact=True).wait_for(state="visible")

        assert page.get_by_text("Checkout: Complete!", exact=True).is_visible()
        assert page.get_by_text("Thank you for your order!", exact=True).is_visible()

        with page.expect_download(timeout=15000) as download_info:
            page.locator("[data-test='generate-pdf-order']").click()

        download = download_info.value

        print("Download started:", download.suggested_filename)

        download.save_as("order_receipt.pdf")

        print("PDF saved successfully!")

    
        browser.close()