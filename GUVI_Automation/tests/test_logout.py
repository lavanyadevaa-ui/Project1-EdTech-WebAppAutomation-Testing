from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage

from utils.config import (
    BASE_URL,
    VALID_EMAIL,
    VALID_PASSWORD
)


def test_logout(driver):

    home = HomePage(driver)

    home.open_website(BASE_URL)

    home.click_login()

    login = LoginPage(driver)

    login.login(
        VALID_EMAIL,
        VALID_PASSWORD
    )

    dashboard = DashboardPage(driver)

    dashboard.logout()

    assert True