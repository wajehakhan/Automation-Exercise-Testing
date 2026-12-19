from selenium import webdriver

def test_products_page():
    driver = webdriver.Chrome()

    try:
        driver.get("https://automationexercise.com/products")

        assert "Automation Exercise" in driver.title
        assert "All Products" in driver.page_source

    finally:
        driver.quit()