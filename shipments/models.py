from django.db import models
from bookings.models import Booking


class Shipment(models.Model):
    class Status(models.TextChoices):
        PENDING = 'pending', 'Pending'
        PICKED_UP = 'picked_up', 'Picked up'
        IN_TRANSIT = 'in_transit', 'In transit'
        DELIVERED = 'delivered', 'Delivered'
        DELAYED = 'delayed', 'Delayed'

    tracking_number = models.CharField(max_length=40, unique=True)
    booking = models.OneToOneField(Booking, on_delete=models.PROTECT, related_name='shipment')
    origin = models.CharField(max_length=200)
    destination = models.CharField(max_length=200)
    estimated_delivery = models.DateField(blank=True, null=True)
    actual_delivery = models.DateField(blank=True, null=True)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)
    last_location = models.CharField(max_length=200, blank=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-updated_at']

    def __str__(self):
        return self.tracking_number
