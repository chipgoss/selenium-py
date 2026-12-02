import os
import time

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from pages.login_page import LoginPage
from selenium.webdriver.support import expected_conditions as EC


def test_login(driver):
    page = LoginPage(driver)
    page.open()

    assert page.is_title_matches(), "Title does not match on homepage!"

    #Steps
    page.enter_user("tomsmith")  # ← missing
    page.enter_pass("SuperSecretPassword!")  # ← missing
    page.click_submit()

    #time.sleep(3)                  # Wait for results to load
    page.wait.until(EC.url_contains("secure"))  # Wait until the URL contains "secure"

    #actual_title = driver.title.lower()
    logged_in_url = driver.current_url.lower()
    assert "secure" in logged_in_url, f"Expected 'secure' in url, but got '{logged_in_url}'"

    print("Test passed successfully!")


