# Hotel Reservation System REST API

A robust REST API for managing hotel reservations, built with Django Rest Framework and ready for deployment on AWS Elastic Beanstalk.

## API Endpoints

### 1. Get List of Hotels
- **URL**: `/api/getListOfHotels/`
- **Method**: `GET`
- **Description**: Returns a list of all available hotels.
- **Sample Response**:
  ```json
  [
    {
      "id": 1,
      "name": "Marriott",
      "location": "Halifax",
      "description": "Luxury stay in the heart of Halifax.",
      "price_per_night": "250.00"
    },
    ...
  ]
  ```

### 2. Create Reservation
- **URL**: `/api/reservationConfirmation/`
- **Method**: `POST`
- **Description**: Creates a new hotel reservation and returns a confirmation number.
- **Input JSON**:
  ```json
  {
    "hotel_name": "Marriott",
    "checkin": "2026-04-01",
    "checkout": "2026-04-05",
    "guests_list": [
      { "guest_name": "John Doe", "gender": "Male" },
      { "guest_name": "Jane Doe", "gender": "Female" }
    ]
  }
  ```
- **Sample Response**:
  ```json
  {
    "confirmation_number": "A1B2C3"
  }
  ```

## Setup and Running Locally

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run Migrations**:
   ```bash
   python manage.py migrate
   ```

3. **Seed Data**:
   ```bash
   python seed_hotels.py
   ```

4. **Start Server**:
   ```bash
   python manage.py runserver
   ```

## Deployment

This project is configured for **AWS Elastic Beanstalk**.
- Infrastructure config: `.ebextensions/django.config`
- Web server: `gunicorn` (configured in `Procfile`)

## Credentials/API Keys
- **Authentication**: None required for this implementation (Open API).
- **Admin Access**: Can be created using `python manage.py createsuperuser`.

---
**Developed for MCDA5550 REST API Project**
**Student ID**: A00494129
**Due Date**: March 25, 2026
