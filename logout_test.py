
import os
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium_tests.driver_setup import create_driver


def test_logout():

    email_address = os.getenv("TEST_EMAIL")
    password_value = os.getenv("TEST_PASSWORD")

    if not email_address or not password_value:
        pytest.skip("Login credentials are not configured.")

    driver = create_driver()

    try:
        wait = WebDriverWait(driver, 20)

        driver.get("https://automationexercise.com/login")

        email = wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//input[@data-qa='login-email']")
            )
        )
        email.send_keys(email_address)

        password = driver.find_element(
            By.XPATH, "//input[@data-qa='login-password']"
        )
        password.send_keys(password_value)

        driver.find_element(
            By.XPATH, "//button[@data-qa='login-button']"
        ).click()

        logout_button = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//a[contains(text(),'Logout')]")
            )
        )

        logout_button.click()

        wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//input[@data-qa='login-email']")
            )
        )

        assert "Login to your account" in driver.page_source

    finally:
        driver.quit()
