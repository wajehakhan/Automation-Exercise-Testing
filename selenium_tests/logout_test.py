from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from getpass import getpass

def test_logout():

    email_address = input("Enter your registered email: ")
    password_value = getpass("Enter your password: ")

    driver = webdriver.Chrome()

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