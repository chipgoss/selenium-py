from selenium.webdriver.common.by import By


class DuckDuckGoLocators:
    PAGE_TITLE = (By.TAG_NAME, "title")
    SEARCH_BOX = (By.NAME, "q")