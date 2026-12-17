from pathlib import Path

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service

from ui_tests.pages.register_page import RegisterPage
from ui_tests.pages.login_page import LoginPage

DRIVER_PATH = Path(__file__).resolve().parents[1] / "drivers" / "chromedriver.exe"


@pytest.fixture
def driver():
    """复用已经通过 9222 端口打开的 Chrome。"""
    options = Options()
    options.add_experimental_option("debuggerAddress", "127.0.0.1:9222")

    browser = webdriver.Chrome(service=Service(str(DRIVER_PATH)), options=options)
    yield browser


@pytest.fixture
def login_page(driver):
    page = LoginPage(driver)
    page.open()
    return page

@pytest.fixture
def register_page(driver):
    page = RegisterPage(driver)
    page.open()
    return page
