from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class HomePage(BasePage):

    LOGIN_BUTTON = (
        By.XPATH,
        "(//button[@id='login-btn'])[1]"
    )

    SIGNUP_BUTTON = (
        By.XPATH,
        "(//button[@class='⭐️1bsc5q-0 text-base font-medium px-4 py-2 rounded-md border secondary-color header-primary-btn max-lg:min-w-24 text-center btn-size'][normalize-space()='Sign up'])[1]"
    )

    def open_website(self, url):
        self.driver.get(url)

    def click_login(self):
        self.click(self.LOGIN_BUTTON)

    def click_signup(self):
        self.click(self.SIGNUP_BUTTON)

    def login_button_displayed(self):
        return self.driver.find_element(
            *self.LOGIN_BUTTON
        ).is_displayed()

    def signup_button_displayed(self):
        return self.driver.find_element(
            *self.SIGNUP_BUTTON
        ).is_displayed()