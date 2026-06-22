import pytest
from selenium import webdriver

# Fixture to launch browser before test execution
@pytest.fixture()
def setup_launch_browser():
# Launch Chrome browser
    driver = webdriver.Chrome()
# Maximize browser window
    driver.maximize_window()
# Navigate to the World Population Clock page
    driver.get(
        "https://www.theworldcounts.com/challenges/planet-earth/state-of-the-planet/world-population-clock-live"
    )
 # Provide driver object to the test method
    yield driver
  # Close the browser after test execution
    driver.quit()