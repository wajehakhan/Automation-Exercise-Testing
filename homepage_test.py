from selenium_tests.driver_setup import create_driver
from selenium import webdriver

def test_homepage():
    driver = create_driver()
    try:
        driver.get("https://automationexercise.com/")

        assert "Automation Exercise" in driver.title

    finally:
        driver.quit()