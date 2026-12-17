from pathlib import Path

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class LoginPage:
    URL = (Path(__file__).resolve().parents[2] / "web" / "login.html").as_uri()

    USERNAME = (By.ID, "username")
    PASSWORD = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-btn")
    MESSAGE = (By.ID, "message")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 5)

    def open(self):
        self.driver.get(self.URL)

    def login(self, username, password):
        username_input = self.driver.find_element(*self.USERNAME)
        password_input = self.driver.find_element(*self.PASSWORD)

        username_input.clear()
        username_input.send_keys(username)
        password_input.clear()
        password_input.send_keys(password)

        self.driver.find_element(*self.LOGIN_BUTTON).click()

    def get_message(self):
        return self.driver.find_element(*self.MESSAGE).text

    def wait_for_message(self, text):
        self.wait.until(
            EC.text_to_be_present_in_element(self.MESSAGE, text)
        )
        return self.get_message()
