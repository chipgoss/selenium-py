import time
from pages.duckduckgo_page import DuckDuckGoPage


def test_duckduck_search(driver):
    page = DuckDuckGoPage(driver)
    page.open()

    assert page.is_title_matches(), "Title does not match on homepage!"

    page.search("Selenium")

    time.sleep(3)

    actual_title = driver.title.lower()
    assert "selenium" in actual_title, f"Expected 'selenium' in title, but got '{actual_title}'"

    print("Test passed successfully!")