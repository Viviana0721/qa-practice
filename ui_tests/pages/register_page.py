from pathlib import Path

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

class RegisterPage:
    URL = (Path(__file__).resolve().parents[2] / "web" / "register.html").as_uri()

    USERNAME = (By.ID,"username")
    EMAIL = (By.ID,"email")
    PASSWORD = (By.ID,"password")
    CONFIRM_PASSWORD = (By.ID,"confirm-password")
    REGISTER_BTN = (By.ID,"register-btn")
    MESSAGE = (By.ID,"message")

    def __init__(self,driver):
        self.driver = driver
        self.wait = WebDriverWait(driver,5)

    def open(self):
        self.driver.get(self.URL)

    def register(self,username,email,password,confirm_password):
        username_input = self.driver.find_element(*self.USERNAME)
        email_input = self.driver.find_element(*self.EMAIL)
        password_input = self.driver.find_element(*self.PASSWORD)
        confirm_password_input = self.driver.find_element(*self.CONFIRM_PASSWORD)

        username_input.clear()
        username_input.send_keys(username)
        email_input.clear()
        email_input.send_keys(email)
        password_input.clear()
        password_input.send_keys(password)
        confirm_password_input.clear()
        confirm_password_input.send_keys(confirm_password)

        self.driver.find_element(*self.REGISTER_BTN).click()

    def get_message(self):
        return self.driver.find_element(*self.MESSAGE).text

    def wait_for_message(self,text):
        self.wait.until(EC.text_to_be_present_in_element(self.MESSAGE, text))
        return self.get_message()