from selenium_tests.driver_setup import create_driver
from selenium import webdriver

def test_products_page():
    driver = create_driver()

    try:
        driver.get("https://automationexercise.com/products")

        assert "Automation Exercise" in driver.title
        assert "All Products" in driver.page_source

    finally:
        driver.quit()