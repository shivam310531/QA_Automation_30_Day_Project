import pytest
from playwright.sync_api import sync_playwright

def test_add_to_cart_backpack():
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

        total = page.locator("[data-test='total-label']").inner_text()
        tax =page.locator("[data-test='tax-label']").inner_text()

        print("Total_price:", total)
        print("Tax:",tax)

        assert overview_price==product_price

        item_total=page.locator("[data-test='subtotal-label']").inner_text()
        print("Checkout subtotal:", item_total)

        expected_subtotal = float(product_price.replace("$", ""))
        actual_subtotal = float(item_total.split("$")[1])

        assert actual_subtotal == expected_subtotal

        print("Subtotal validation passed!")

        expected_tax = round(expected_subtotal * 0.08, 2)
        expected_total = round(expected_subtotal + expected_tax, 2)

        actual_tax = float(tax.split("$")[1])
        actual_total = float(total.split("$")[1])

        assert actual_tax == expected_tax
        assert actual_total == expected_total

        print("Tax mathematical validation passed!")
        print("Total mathematical validation passed!")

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



def test_add_to_cart_bike_light():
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

        product = page.locator("[data-test='inventory-item']").filter(has_text="Sauce Labs Bike Light")

        assert product.count() == 1

        product_name = product.locator("[data-test='inventory-item-name']").inner_text()
        product_price = product.locator("[data-test='inventory-item-price']").inner_text()

        assert product_name == "Sauce Labs Bike Light"
        print("Product:", product_name)
        print("Price:", product_price)



        page.locator("[data-test='add-to-cart-sauce-labs-bike-light']").click()
        page.locator("[data-test='shopping-cart-link']").click()

        cart_badge = page.locator("[data-test='shopping-cart-badge']")
        assert cart_badge.inner_text() == "1"

        cart_product = page.locator("[data-test='inventory-item']")

        assert cart_product.count() == 1
        assert cart_product.locator("[data-test='inventory-item-name']").inner_text() == product_name
        assert cart_product.locator("[data-test='inventory-item-price']").inner_text() == product_price
        page.get_by_text("Sauce Labs Bike Light", exact=True).wait_for(state="visible")

        assert page.get_by_text("Sauce Labs Bike Light", exact=True).is_visible()

        page.get_by_role("button", name="checkout").click()


        page.locator("[data-test='firstName']").fill("Shivam")
        page.locator("[data-test='lastName']").fill("Sharma")
        page.locator("[data-test='postalCode']").fill("122001")
        page.get_by_role("button", name="continue").click()
        page.get_by_text("Checkout: Overview", exact=True).wait_for(state="visible")


        assert page.get_by_text("Checkout: Overview", exact=True).is_visible()
        overview_price=page.locator("[data-test='inventory-item-price']").inner_text()

        total = page.locator("[data-test='total-label']").inner_text()
        tax =page.locator("[data-test='tax-label']").inner_text()
        
        print("Total_price:", total)
        print("Tax:",tax)

        assert overview_price==product_price

        item_total=page.locator("[data-test='subtotal-label']").inner_text()
        print("Checkout subtotal:", item_total)
        expected_subtotal = float(product_price.replace("$", ""))
        actual_subtotal = float(item_total.split("$")[1])

        assert actual_subtotal == expected_subtotal

        print("Subtotal validation passed!")

        expected_tax = round(expected_subtotal * 0.08, 2)
        expected_total = round(expected_subtotal + expected_tax, 2)

        actual_tax = float(tax.split("$")[1])
        actual_total = float(total.split("$")[1])

        assert actual_tax == expected_tax
        assert actual_total == expected_total

        print("Tax mathematical validation passed!")
        print("Total mathematical validation passed!")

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

def test_add_to_cart_bolt_tshirt():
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

        product = page.locator("[data-test='inventory-item']").filter(has_text="Sauce Labs Bolt T-Shirt")

        assert product.count() == 1

        product_name = product.locator("[data-test='inventory-item-name']").inner_text()
        product_price = product.locator("[data-test='inventory-item-price']").inner_text()

        assert product_name == "Sauce Labs Bolt T-Shirt"
        print("Product:", product_name)
        print("Price:", product_price)



        page.locator("[data-test='add-to-cart-sauce-labs-bolt-t-shirt']").click()
        page.locator("[data-test='shopping-cart-link']").click()

        cart_badge = page.locator("[data-test='shopping-cart-badge']")
        assert cart_badge.inner_text() == "1"

        cart_product = page.locator("[data-test='inventory-item']")

        assert cart_product.count() == 1
        assert cart_product.locator("[data-test='inventory-item-name']").inner_text() == product_name
        assert cart_product.locator("[data-test='inventory-item-price']").inner_text() == product_price
        page.get_by_text("Sauce Labs Bolt T-Shirt", exact=True).wait_for(state="visible")

        assert page.get_by_text("Sauce Labs Bolt T-Shirt", exact=True).is_visible()

        page.get_by_role("button", name="checkout").click()


        page.locator("[data-test='firstName']").fill("Shivam")
        page.locator("[data-test='lastName']").fill("Sharma")
        page.locator("[data-test='postalCode']").fill("122001")
        page.get_by_role("button", name="continue").click()
        page.get_by_text("Checkout: Overview", exact=True).wait_for(state="visible")


        assert page.get_by_text("Checkout: Overview", exact=True).is_visible()
        overview_price=page.locator("[data-test='inventory-item-price']").inner_text()

        total = page.locator("[data-test='total-label']").inner_text()
        tax =page.locator("[data-test='tax-label']").inner_text()
        
        print("Total_price:", total)
        print("Tax:",tax)

        assert overview_price==product_price

        item_total=page.locator("[data-test='subtotal-label']").inner_text()
        print("Checkout subtotal:", item_total)

        expected_subtotal = float(product_price.replace("$", ""))
        actual_subtotal = float(item_total.split("$")[1])

        assert actual_subtotal == expected_subtotal

        print("Subtotal validation passed!")

        expected_tax = round(expected_subtotal * 0.08, 2)
        expected_total = round(expected_subtotal + expected_tax, 2)

        actual_tax = float(tax.split("$")[1])
        actual_total = float(total.split("$")[1])

        assert actual_tax == expected_tax
        assert actual_total == expected_total

        print("Tax mathematical validation passed!")
        print("Total mathematical validation passed!")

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

def test_add_to_cart_fleece_jacket():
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

        product = page.locator("[data-test='inventory-item']").filter(has_text="Sauce Labs Fleece Jacket")

        assert product.count() == 1

        product_name = product.locator("[data-test='inventory-item-name']").inner_text()
        product_price = product.locator("[data-test='inventory-item-price']").inner_text()

        assert product_name == "Sauce Labs Fleece Jacket"
        print("Product:", product_name)
        print("Price:", product_price)



        page.locator("[data-test='add-to-cart-sauce-labs-fleece-jacket']").click()
        page.locator("[data-test='shopping-cart-link']").click()

        cart_badge = page.locator("[data-test='shopping-cart-badge']")
        assert cart_badge.inner_text() == "1"

        cart_product = page.locator("[data-test='inventory-item']")

        assert cart_product.count() == 1
        assert cart_product.locator("[data-test='inventory-item-name']").inner_text() == product_name
        assert cart_product.locator("[data-test='inventory-item-price']").inner_text() == product_price
        page.get_by_text("Sauce Labs Fleece Jacket", exact=True).wait_for(state="visible")

        assert page.get_by_text("Sauce Labs Fleece Jacket", exact=True).is_visible()

        page.get_by_role("button", name="checkout").click()


        page.locator("[data-test='firstName']").fill("Shivam")
        page.locator("[data-test='lastName']").fill("Sharma")
        page.locator("[data-test='postalCode']").fill("122001")
        page.get_by_role("button", name="continue").click()
        page.get_by_text("Checkout: Overview", exact=True).wait_for(state="visible")


        assert page.get_by_text("Checkout: Overview", exact=True).is_visible()
        overview_price=page.locator("[data-test='inventory-item-price']").inner_text()

        total = page.locator("[data-test='total-label']").inner_text()
        tax =page.locator("[data-test='tax-label']").inner_text()
        
        print("Total_price:", total)
        print("Tax:",tax)

        assert overview_price==product_price

        item_total=page.locator("[data-test='subtotal-label']").inner_text()
        print("Checkout subtotal:", item_total)

        expected_subtotal = float(product_price.replace("$", ""))
        actual_subtotal = float(item_total.split("$")[1])

        assert actual_subtotal == expected_subtotal

        print("Subtotal validation passed!")

        expected_tax = round(expected_subtotal * 0.08, 2)
        expected_total = round(expected_subtotal + expected_tax, 2)

        actual_tax = float(tax.split("$")[1])
        actual_total = float(total.split("$")[1])

        assert actual_tax == expected_tax
        assert actual_total == expected_total

        print("Tax mathematical validation passed!")
        print("Total mathematical validation passed!")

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

def test_add_to_cart_onesie():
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

        product = page.locator("[data-test='inventory-item']").filter(has_text="Sauce Labs Onesie")

        assert product.count() == 1

        product_name = product.locator("[data-test='inventory-item-name']").inner_text()
        product_price = product.locator("[data-test='inventory-item-price']").inner_text()

        assert product_name == "Sauce Labs Onesie"
        print("Product:", product_name)
        print("Price:", product_price)



        page.locator("[data-test='add-to-cart-sauce-labs-onesie']").click()
        page.locator("[data-test='shopping-cart-link']").click()

        cart_badge = page.locator("[data-test='shopping-cart-badge']")
        assert cart_badge.inner_text() == "1"

        cart_product = page.locator("[data-test='inventory-item']")

        assert cart_product.count() == 1
        assert cart_product.locator("[data-test='inventory-item-name']").inner_text() == product_name
        assert cart_product.locator("[data-test='inventory-item-price']").inner_text() == product_price
        page.get_by_text("Sauce Labs Onesie", exact=True).wait_for(state="visible")

        assert page.get_by_text("Sauce Labs Onesie", exact=True).is_visible()

        page.get_by_role("button", name="checkout").click()


        page.locator("[data-test='firstName']").fill("Shivam")
        page.locator("[data-test='lastName']").fill("Sharma")
        page.locator("[data-test='postalCode']").fill("122001")
        page.get_by_role("button", name="continue").click()
        page.get_by_text("Checkout: Overview", exact=True).wait_for(state="visible")


        assert page.get_by_text("Checkout: Overview", exact=True).is_visible()
        overview_price=page.locator("[data-test='inventory-item-price']").inner_text()

        total = page.locator("[data-test='total-label']").inner_text()
        tax =page.locator("[data-test='tax-label']").inner_text()
        
        print("Total_price:", total)
        print("Tax:",tax)

        assert overview_price==product_price

        item_total=page.locator("[data-test='subtotal-label']").inner_text()
        print("Checkout subtotal:", item_total)

        expected_subtotal = float(product_price.replace("$", ""))
        actual_subtotal = float(item_total.split("$")[1])

        assert actual_subtotal == expected_subtotal

        print("Subtotal validation passed!")

        expected_tax = round(expected_subtotal * 0.08, 2)
        expected_total = round(expected_subtotal + expected_tax, 2)

        actual_tax = float(tax.split("$")[1])
        actual_total = float(total.split("$")[1])

        assert actual_tax == expected_tax
        assert actual_total == expected_total

        print("Tax mathematical validation passed!")
        print("Total mathematical validation passed!")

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


def test_add_to_cart_red_tshirt():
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

        product = page.locator(".inventory_item").filter(has_text="Test.allTheThings() T-Shirt (Red)")

        assert product.count() == 1

        product_name = product.locator("[data-test='inventory-item-name']").inner_text()
        product_price = product.locator("[data-test='inventory-item-price']").inner_text()

        assert product_name == "Test.allTheThings() T-Shirt (Red)"
        print("Product:", product_name)
        print("Price:", product_price)



        page.locator("[data-test='add-to-cart-test.allthethings()-t-shirt-(red)']").click()
        page.locator("[data-test='shopping-cart-link']").click()

        cart_badge = page.locator("[data-test='shopping-cart-badge']")
        assert cart_badge.inner_text() == "1"

        cart_product = page.locator("[data-test='inventory-item']")

        assert cart_product.count() == 1
        assert cart_product.locator("[data-test='inventory-item-name']").inner_text() == product_name
        assert cart_product.locator("[data-test='inventory-item-price']").inner_text() == product_price
        page.get_by_text("Test.allTheThings() T-Shirt (Red)", exact=True).wait_for(state="visible")

        assert page.get_by_text("Test.allTheThings() T-Shirt (Red)", exact=True).is_visible()

        page.get_by_role("button", name="checkout").click()


        page.locator("[data-test='firstName']").fill("Shivam")
        page.locator("[data-test='lastName']").fill("Sharma")
        page.locator("[data-test='postalCode']").fill("122001")
        page.get_by_role("button", name="continue").click()
        page.get_by_text("Checkout: Overview", exact=True).wait_for(state="visible")


        assert page.get_by_text("Checkout: Overview", exact=True).is_visible()
        overview_price=page.locator("[data-test='inventory-item-price']").inner_text()

        total = page.locator("[data-test='total-label']").inner_text()
        tax =page.locator("[data-test='tax-label']").inner_text()
        
        print("Total_price:", total)
        print("Tax:",tax)

        assert overview_price==product_price

        item_total=page.locator("[data-test='subtotal-label']").inner_text()
        print("Checkout subtotal:", item_total)

        expected_subtotal = float(product_price.replace("$", ""))
        actual_subtotal = float(item_total.split("$")[1])

        assert actual_subtotal == expected_subtotal

        print("Subtotal validation passed!")

        expected_tax = round(expected_subtotal * 0.08, 2)
        expected_total = round(expected_subtotal + expected_tax, 2)

        actual_tax = float(tax.split("$")[1])
        actual_total = float(total.split("$")[1])

        assert actual_tax == expected_tax
        assert actual_total == expected_total

        print("Tax mathematical validation passed!")
        print("Total mathematical validation passed!")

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
