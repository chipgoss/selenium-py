
from pages.bing_page import BingPage



def test_bing_search(driver):
    page = BingPage(driver)
    page.open()

    assert page.is_title_matches(), "Title does not match on homepage!"

    page.search("Selenium")

    page.wait.until(lambda d: "selenium" in d.title.lower())  # Wait until the title contains "selenium"


    actual_title = page.get_title().lower()

    assert "selenium" in actual_title, f"Expected 'selenium' in title, but got '{actual_title}'"

    print("Test passed successfully!")