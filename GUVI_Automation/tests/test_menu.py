from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage

from utils.config import (
    BASE_URL,
    VALID_EMAIL,
    VALID_PASSWORD
)


def test_menu_validation(driver):

    home = HomePage(driver)

    home.open_website(BASE_URL)

    home.click_login()

    login = LoginPage(driver)

    login.login(
        VALID_EMAIL,
        VALID_PASSWORD
    )

    dashboard = DashboardPage(driver)

    assert dashboard.verify_courses()

    assert dashboard.verify_live_classes()

    assert dashboard.verify_practice()