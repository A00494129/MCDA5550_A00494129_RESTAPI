import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hotel_project.settings')
django.setup()

from hotel_api.models import Hotel

hotels = [
    {"name": "Marriott", "location": "Halifax", "description": "Luxury stay in the heart of Halifax.", "price_per_night": 250.00},
    {"name": "Hilton", "location": "Toronto", "description": "Comfortable rooms with amazing views.", "price_per_night": 300.00},
    {"name": "Sheraton", "location": "Vancouver", "description": "Elegant experience near the harbor.", "price_per_night": 280.00},
    {"name": "Westin", "location": "Montreal", "description": "Modern amenities and great service.", "price_per_night": 220.00},
]

for hotel_data in hotels:
    Hotel.objects.get_or_create(name=hotel_data['name'], defaults=hotel_data)

print("Database seeded with hotels!")
