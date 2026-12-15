from pages.login_page import LoginPage
from selenium.webdriver.support import expected_conditions as EC


def test_login(driver):
    page = LoginPage(driver)
    page.open()

    assert page.is_title_matches(), "Title does not match on homepage!"

    # Enter credentials and submit the login form.
    page.enter_user("tomsmith")
    page.enter_pass("SuperSecretPassword!")
    page.click_submit()

    page.wait.until(EC.url_contains("secure"))  # Wait until the URL contains "secure"

    logged_in_url = driver.current_url.lower()
    assert "secure" in logged_in_url, f"Expected 'secure' in url, but got '{logged_in_url}'"

    print("Test passed successfully!")

