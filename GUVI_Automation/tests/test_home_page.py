from pages.home_page import HomePage

from utils.config import BASE_URL


def test_home_page_title(driver):

    home = HomePage(driver)

    home.open_website(BASE_URL)

    assert "GUVI" in home.get_title()


def test_login_button_visible(driver):

    home = HomePage(driver)

    home.open_website(BASE_URL)

    assert home.login_button_displayed()


def test_signup_button_visible(driver):

    home = HomePage(driver)

    home.open_website(BASE_URL)

    assert home.signup_button_displayed()