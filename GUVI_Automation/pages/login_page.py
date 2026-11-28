from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):

    EMAIL = (
        By.ID,
        "email"
    )

    PASSWORD = (
        By.ID,
        "password"
    )

    LOGIN_BUTTON = (
        By.ID,
        "login-btn"
    )

    def login(self, email, password):

        self.enter_text(
            self.EMAIL,
            email
        )

        self.enter_text(
            self.PASSWORD,
            password
        )

        self.click(
            self.LOGIN_BUTTON
        )




    def error_displayed(self):

        try:
            error = self.driver.find_element(*self.ERROR_MESSAGE)

            print("Error Text:", error.text)

            return error.is_displayed()

        except Exception as e:
            print("Error:", e)
            return False