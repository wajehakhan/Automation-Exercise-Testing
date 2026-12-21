from selenium_tests.driver_setup import create_driver
import csv
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_product_search_with_csv():

    with open("selenium_tests/search_data.csv", "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            search_term = row["search_term"]
            expected_product = row["expected_product"]

            driver = create_driver()

            try:
                driver.get("https://automationexercise.com/products")

                search_box = WebDriverWait(driver, 10).until(
                    EC.presence_of_element_located((By.ID, "search_product"))
                )

                search_box.send_keys(search_term)

                driver.find_element(By.ID, "submit_search").click()

                WebDriverWait(driver, 10).until(
                    EC.presence_of_element_located((By.CLASS_NAME, "productinfo"))
                )

                assert expected_product.lower() in driver.page_source.lower()

                print("Passed:", search_term)

            finally:
                driver.quit()
