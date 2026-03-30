from selenium import webdriver
from selenium.webdriver.common.by import By
import time

def test_login():
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/login")

    # Enter username
    driver.find_element(By.ID, "username").send_keys("Manisha")

    # Enter password
    driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")

    # Click login
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

    time.sleep(2)

    # Verify login success
    assert "Secure Area" in driver.page_source

    driver.quit()