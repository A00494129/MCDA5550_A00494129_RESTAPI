import os
import django
import json
from django.test import Client

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hotel_project.settings')
django.setup()

client = Client()

print("Testing GET /api/getListOfHotels/...")
response = client.get('/api/getListOfHotels/')
print(f"Status: {response.status_code}")
if response.status_code == 200:
    print("Hotels list retrieved successfully.")
    # print(json.dumps(response.json(), indent=2))

print("\nTesting POST /api/reservationConfirmation/...")
data = {
    "hotel_name": "Marriott",
    "checkin": "2026-04-01",
    "checkout": "2026-04-05",
    "guests_list": [
        { "guest_name": "John Doe", "gender": "Male" },
        { "guest_name": "Jane Doe", "gender": "Female" }
    ]
}
response = client.post(
    '/api/reservationConfirmation/',
    data=json.dumps(data),
    content_type='application/json'
)
print(f"Status: {response.status_code}")
if response.status_code == 201:
    print("Reservation created successfully!")
    print(f"Response: {response.json()}")
else:
    print(f"Error: {response.json()}")
