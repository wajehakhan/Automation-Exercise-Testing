from selenium import webdriver

def test_homepage():
    driver = webdriver.Chrome()

    try:
        driver.get("https://automationexercise.com/")

        assert "Automation Exercise" in driver.title

    finally:
        driver.quit()