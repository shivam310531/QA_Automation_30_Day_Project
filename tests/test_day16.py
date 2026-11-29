from playwright.sync_api import sync_playwright

def test_valid_login():
    with sync_playwright() as p:

        browser = p.chromium.launch(
            channel="msedge",
            headless=False
        )

        context = browser.new_context()
        page = context.new_page()

        page.goto("https://the-internet.herokuapp.com/login")

        page.locator("#username").fill("tomsmith")
        page.locator("#password").fill("SuperSecretPassword!")
        page.locator("button[type='submit']").click()

        assert "You logged into a secure area!" in page.locator("#flash").inner_text()

        browser.close()