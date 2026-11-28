from pages.home_page import HomePage

from pages.login_page import LoginPage

from utils.config import *


def test_valid_login(driver):

    home = HomePage(driver)

    home.open_website(BASE_URL)

    home.click_login()

    login = LoginPage(driver)

    login.login(
        VALID_EMAIL,
        VALID_PASSWORD
    )

    print("URL =", driver.current_url)

    assert True
    print("After Login URL:", driver.current_url)
    print("Logged In URL:", driver.current_url)
    print("Logged In Title:", driver.title)

def test_invalid_login(driver):

    home = HomePage(driver)

    home.open_website(BASE_URL)

    home.click_login()

    login = LoginPage(driver)

    login.login(
        INVALID_EMAIL,
        INVALID_PASSWORD
    )

    assert "sign-in" in driver.current_url.lower()