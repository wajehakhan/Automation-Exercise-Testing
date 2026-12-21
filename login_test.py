from selenium_tests.driver_setup import create_driver
from selenium import webdriver

def test_login_page():
    driver = create_driver()

    try:
        driver.get("https://automationexercise.com/login")

        assert "Automation Exercise" in driver.title
        assert "Login to your account" in driver.page_source

    finally:
        driver.quit()