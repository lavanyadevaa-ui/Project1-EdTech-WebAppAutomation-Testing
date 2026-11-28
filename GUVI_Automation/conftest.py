import sys
import os

sys.path.append(
    os.path.dirname(os.path.abspath(__file__))
)
import pytest

from selenium import webdriver

from selenium.webdriver.chrome.service import Service

from webdriver_manager.chrome import ChromeDriverManager


@pytest.fixture(scope="function")
def driver():

    options = webdriver.ChromeOptions()

    driver = webdriver.Chrome(
        service=Service(
            ChromeDriverManager().install()
        ),
        options=options
    )

    driver.maximize_window()

    yield driver

    driver.quit()