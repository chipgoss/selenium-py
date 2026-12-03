from selenium.webdriver.common.by import By


class LoginLocators:
    PAGE_TITLE = "The Internet"

    USERNAME = (By.ID, "username")
    PASSWORD = (By.ID, "password")
    SUBMIT_BUTTON = (By.TAG_NAME, "button")
