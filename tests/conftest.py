import os

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from fake_robot import FakeRobot


@pytest.fixture
def driver():
    options = Options()
    is_ci = (
        os.getenv('JENKINS_URL') is not None
        or os.getenv('GITHUB_ACTIONS', '').lower() == 'true'
    )

    if is_ci:
        print("Detected CI environment: forcing headless mode")
        options.add_argument("--headless")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
    else:
        print("Detected Local Environment: Opening Browser Window")
        options.add_argument("--start-maximized")

    driver = webdriver.Chrome(options=options)
    # hand driver to the test; the whole test runs HERE, then teardown below
    yield driver #Here we yield the driver to the test function, allowing it to use the driver for its operations.
    driver.quit()

#Make a fixture called robot that returns FakeRobot(). Then each test takes robot as a parameter, and you delete that first line.
@pytest.fixture
def robot():
    return FakeRobot()