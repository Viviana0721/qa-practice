from pathlib import Path

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

service = Service(str(Path(__file__).resolve().parents[1] / "drivers" / "chromedriver.exe"))

options = Options()
options.add_experimental_option("debuggerAddress", "127.0.0.1:9222")

driver = webdriver.Chrome(service=service, options=options)
print("当前页面:", driver.current_url)
print("标题:", driver.title)

driver.get("data:text/html,<html><body><h1 id='t'>Hello Selenium</h1></body></html>")
print("页面文字:", driver.find_element("id", "t").text)

# 暂时不调用 driver.quit()，保留浏览器窗口，方便观察
