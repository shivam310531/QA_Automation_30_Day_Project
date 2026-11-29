from playwright.sync_api import sync_playwright

def test_role_locator():

    with sync_playwright() as p:

        browser = p.chromium.launch(
            channel="msedge",
            headless=False
        )

        page = browser.new_page()
        
        page.goto("https://the-internet.herokuapp.com/login")

        page.locator("#username").fill("tomsmith")
        page.locator("#password").fill("SuperSecretPassword!")

        assert page.locator("#username").input_value()=="tomsmith"
        assert page.locator("#password").input_value()=="SuperSecretPassword!"

        print("Form fields filled successfully!")

        page.get_by_role("button", name='Login').click()

        assert "You logged into a secure area!" in page.locator("#flash").inner_text()

        print("Form submitted successfully!")

        browser.close()

def test_dropdown():
    with sync_playwright() as p:
        browser=p.chromium.launch(channel="msedge", headless=False)
        page=browser.new_page()

        page.goto("https://the-internet.herokuapp.com/dropdown")

        dropdown= page.locator("#dropdown")
        dropdown.select_option("1")

        assert dropdown.input_value()=="1"

        print("Dropdown selection successful!")

        input("Press Enter to close the browser!")

        browser.close()

def test_radio_checkboxes():
    with sync_playwright() as p:
        browser=p.chromium.launch(channel="msedge", headless=False)
        page=browser.new_page()

        page.goto("https://the-internet.herokuapp.com/checkboxes")

        checkbox= page.locator("//input[@type='checkbox']")
        checkbox.nth(0).click()

        assert checkbox.nth(0).is_checked()

        print("Checkbox selection successful!")

        input("Press Enter to close the browser!")

        browser.close()

def test_radiobuttons():
    with sync_playwright() as p:
        browser=p.chromium.launch(channel="msedge", headless=False)
        page=browser.new_page()

        page.goto("https://demoqa.com/radio-button")

        radio= page.locator("//input[@id='yesRadio']")
        radio.check()

        impressive = page.locator("#impressiveRadio")
        impressive.check()

        assert impressive.is_checked()
        assert not radio.is_checked()


        # assert radio.is_checked()
        print("Succesfully switched the ' radio button!")

        browser.close()

def test_navigation():
    with sync_playwright() as p:
        browser=p.chromium.launch(channel="msedge", headless=False)
        page=browser.new_page()

        page.goto("https://the-internet.herokuapp.com/")

        page.get_by_role("link", name="Form Authentication").click()

        assert page.url.endswith("/login")

        assert page.get_by_text("Login Page").is_visible()

        page.screenshot(path="navigation.png")

        print("Screenshot captured successfully!")



        print("Page content assertion passed!")

        print("Navigation successfull!")

        
        browser.close()