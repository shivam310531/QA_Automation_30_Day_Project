# from playwright.sync_api import sync_playwright
# from pages.login_page import LoginPage


# def test_valid_login():

#     with sync_playwright() as p:
#         browser = p.chromium.launch(
#             channel="msedge",
#             headless=False
#         )

#         page = browser.new_page()

#         page.goto("https://the-internet.herokuapp.com/login")

#         login = LoginPage(page)

#         login.enter_username("tomsmith")
#         login.enter_password("SuperSecretPassword!")
#         login.click_login()

#         assert "You logged into a secure area!" in page.locator("#flash").inner_text()

#         browser.close()

from pages.login_page import LoginPage
from config import BASE_URL
from utils.data_reader import read_json
from pathlib import Path

import pytest

data_file = Path(__file__).parent.parent / "test_data" / "login_data.json"

test_data = read_json(data_file)

# def test_valid_login(page):

#     page.goto(f"{BASE_URL}/login")

#     login = LoginPage(page)

#     login.enter_username(test_data["valid_login"]["username"])
#     login.enter_password(test_data["valid_login"]["password"])
#     login.click_login()

#     assert "You logged into a secure area!" in login.get_success_message()
#     assert test_data["valid_login"]["expected_message"] in login.get_success_message()

@pytest.mark.parametrize("scenario", test_data["login_scenarios"])
def test_login(page, scenario):
    login = LoginPage(page)
    login.open_login_page()

    login.enter_username(scenario["username"])
    login.enter_password(scenario["password"])
    login.click_login()

    assert scenario["expected_message"] in login.get_success_message()

def test_login_page_title(page):
    login = LoginPage(page)
    login.open_login_page()

    assert page.title()=="The Internet"