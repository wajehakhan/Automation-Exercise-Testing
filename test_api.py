import requests
import time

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