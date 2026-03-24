from django.db import models
import uuid

class Hotel(models.Model):
    name = models.CharField(max_length=200)
    location = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    price_per_night = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.name

class Reservation(models.Model):
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE, related_name='reservations')
    checkin = models.DateField()
    checkout = models.DateField()
    confirmation_number = models.CharField(max_length=50, unique=True, editable=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.confirmation_number:
            # Generate a 6-character random confirmation number for a more 'professional' look
            self.confirmation_number = str(uuid.uuid4()).split('-')[0].upper()[:6]
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Reservation {self.confirmation_number} at {self.hotel.name}"

class Guest(models.Model):
    reservation = models.ForeignKey(Reservation, on_delete=models.CASCADE, related_name='guests')
    guest_name = models.CharField(max_length=200)
    gender = models.CharField(max_length=10)

    def __str__(self):
        return self.guest_name
