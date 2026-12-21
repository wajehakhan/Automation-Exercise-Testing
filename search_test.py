from selenium_tests.driver_setup import create_driver
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_search_product():
    driver = create_driver()

    try:
        driver.get("https://automationexercise.com/products")

        search_box = WebDriverWait(driver, 15).until(
            EC.visibility_of_element_located((By.ID, "search_product"))
        )

        search_box.send_keys("Blue Top")
        search_box.send_keys(Keys.ENTER)

        WebDriverWait(driver, 15).until(
            EC.visibility_of_element_located((By.CLASS_NAME, "productinfo"))
        )

        assert "Blue Top" in driver.page_source

    finally:
        driver.quit()