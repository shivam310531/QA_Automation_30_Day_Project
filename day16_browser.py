from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser=p.chromium.launch(
    channel="msedge",
    headless=False
    # args=["--start-maximized"]
    )

    context= browser.new_context()
    # viewport=None
    page=context.new_page()


    page.goto("https://the-internet.herokuapp.com/login")
    username = page.locator("#username")
    password = page.locator("#password")
    login_button = page.locator("button[type='submit']")

    # print(username.count())
    # print(password.count())
    # print(login_button.count())

    username.fill("tomsmith")
    password.fill("SuperSecretPassword!")
    login_button.click()
    assert page.locator("#flash").is_visible()
    print("Login test passed!")


    # page.evaluate("window.moveTo(0, 0); window.resizeTo(screen.width, screen.height)")

    print(page.title())
    input("Press Enter to close the browser.")
    browser.close()
