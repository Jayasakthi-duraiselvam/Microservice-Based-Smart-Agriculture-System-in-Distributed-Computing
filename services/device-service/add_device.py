import requests

url = "http://127.0.0.1:8001/devices"
data = {
    "name": "Soil Sensor 1",
    "type": "soil_moisture",
    "location": "Field A"
}

response = requests.post(url, json=data)
print(response.json())
