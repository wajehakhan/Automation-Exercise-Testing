from selenium import webdriver

def test_login_page():
    driver = webdriver.Chrome()

    try:
        driver.get("https://automationexercise.com/login")

        assert "Automation Exercise" in driver.title
        assert "Login to your account" in driver.page_source

    finally:
        driver.quit()