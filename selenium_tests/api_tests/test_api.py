
import requests
import time

# Test Case 1: Check Products API
def test_api_products_list():
    url = "https://automationexercise.com/api/productsList"

    start_time = time.time()
    response = requests.get(url, timeout=30)
    end_time = time.time()

    data = response.json()

    assert response.status_code == 200
    assert data["responseCode"] == 200
    assert "products" in data
    assert len(data["products"]) > 0

    response_time = end_time - start_time

    print("Status Code:", response.status_code)
    print("Response Time:", round(response_time, 2), "seconds")
    print("Total Products:", len(data["products"]))


# Test Case 2: Check API Response Time
def test_api_response_time():
    url = "https://automationexercise.com/api/productsList"

    start = time.time()
    response = requests.get(url, timeout=30)
    end = time.time()

    response_time = end - start

    assert response.status_code == 200
    assert response_time < 10

    print("API Response Time:", round(response_time, 2), "seconds")
# Test Case 3: Verify Product Details
def test_product_details():
    url = "https://automationexercise.com/api/productsList"

    response = requests.get(url, timeout=30)

    data = response.json()

    assert response.status_code == 200

    product = data["products"][0]

    assert "id" in product
    assert "name" in product
    assert "price" in product
    assert "brand" in product
    assert "category" in product

    print("Product Name:", product["name"])
    print("Product Price:", product["price"])
    print("Product Brand:", product["brand"])