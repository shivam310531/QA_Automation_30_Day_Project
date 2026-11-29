from playwright.sync_api import sync_playwright

def test_role_locator():

    with sync_playwright() as p:

        browser = p.chromium.launch(
            channel="msedge",
            headless=False
        )

        page = browser.new_page()

        page.goto("https://the-internet.herokuapp.com/login")

        username = page.get_by_role("textbox", name="Username")
        login_button = page.get_by_role("button", name="Login")
        print(login_button.count())
        # heading = page.get_by_text("Login Page")
        # print(heading.count() )

        # username_xpath = page.locator("//input[@id='username']")
        # print(username_xpath.count())

        username_css = page.locator("input[name='username']")
        print(username_css.count())
        print("Username Matches:", username_css.count())
        print("Login button matches:",login_button.count())
        username.fill("tomsmith")

        assert username.input_value() == "tomsmith"

        print("Role locator test passed!")

        

        browser.close()

def test_dynamic_element():
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="msedge", headless=False)
        page = browser.new_page()

        page.goto("https://the-internet.herokuapp.com/dynamic_loading/1")

        page.get_by_role("button", name="Start").click()

        message = page.get_by_text("Hello World!")

        message.wait_for(state="visible")
        assert message.is_visible()

        print("Dynamic element test passed!")

        browser.close()