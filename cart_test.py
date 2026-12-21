
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium_tests.driver_setup import create_driver


def test_add_to_cart():

    driver = create_driver()

    try:
        wait = WebDriverWait(driver, 15)

        driver.get("https://automationexercise.com/products")

        add_button = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "(//a[contains(text(),'Add to cart')])[1]")
            )
        )

        add_button.click()

        view_cart = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//u[text()='View Cart']")
            )
        )

        view_cart.click()

        wait.until(
            EC.presence_of_element_located(
                (By.ID, "cart_info")
            )
        )

        assert "Shopping Cart" in driver.page_source

    finally:
        driver.quit()
