import requests

BASE_URL = "http://localhost:8000"

print("=" * 50)
print("Testing GET /predict")
print("=" * 50)
response = requests.get(f"{BASE_URL}/predict")
print(f"Status Code: {response.status_code}")
print(f"Response: {response.json()}\n")

print("=" * 50)
print("Testing POST /predict with actual prediction")
print("=" * 50)

# Test case 1
data1 = {
    "size": 120,
    "nb_rooms": 4,
    "garden": 1
}
response = requests.post(f"{BASE_URL}/predict", json=data1)
print(f"Input: {data1}")
print(f"Predicted Price: €{response.json()['y_pred']:,.2f}\n")

# Test case 2
data2 = {
    "size": 80,
    "nb_rooms": 2,
    "garden": 0
}
response = requests.post(f"{BASE_URL}/predict", json=data2)
print(f"Input: {data2}")
print(f"Predicted Price: €{response.json()['y_pred']:,.2f}")