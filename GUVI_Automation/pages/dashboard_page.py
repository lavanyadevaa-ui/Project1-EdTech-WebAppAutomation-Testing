from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class DashboardPage(BasePage):

    PROFILE_ICON = (
        By.XPATH,
        "//img[@alt='Profile']"
    )

    LOGOUT_BUTTON = (
        By.XPATH,
        "//p[contains(text(),'Sign Out')]"
    )

    COURSE_MENU = (
        By.XPATH,
        "//p[contains(text(),'Courses')]"
    )

    LIVE_CLASS_MENU = (
        By.XPATH,
        "//p[contains(text(),'LIVE Classes')]"
    )

    PRACTICE_MENU = (
        By.XPATH,
        "//p[contains(text(),'Practice')]"
    )

    def logout(self):

        profile = WebDriverWait(self.driver, 20).until(
            EC.element_to_be_clickable(
                self.PROFILE_ICON
            )
        )

        profile.click()

        print("Profile clicked")

        texts = self.driver.find_elements(
            By.TAG_NAME,
            "p"
        )

        for t in texts:
            try:
                if t.text.strip():
                    print("TEXT:", t.text)
            except:
                pass


    def verify_courses(self):

        return WebDriverWait(self.driver, 20).until(
            EC.visibility_of_element_located(
                self.COURSE_MENU
            )
        ).is_displayed()

    def verify_live_classes(self):

        return WebDriverWait(self.driver, 20).until(
            EC.visibility_of_element_located(
                self.LIVE_CLASS_MENU
            )
        ).is_displayed()

    def verify_practice(self):

        return WebDriverWait(self.driver, 20).until(
            EC.visibility_of_element_located(
                self.PRACTICE_MENU
            )
        ).is_displayed()