from selenium.webdriver.common.by import By


class BingLocators:
    PAGE_TITLE = (By.TAG_NAME, "title")
    SEARCH_BOX = (By.ID, "sb_form_q")