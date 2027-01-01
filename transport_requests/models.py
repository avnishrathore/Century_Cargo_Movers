from django.db import models
from customers.models import Customer


class TransportRequest(models.Model):
    class TransportMode(models.TextChoices):
        AIR = 'air', 'Air Freight'
        ROAD = 'road', 'Road Transport'
        RAIL = 'rail', 'Rail Freight'
        SEA = 'sea', 'Sea Freight'
        EXPRESS = 'express', 'Express Delivery'
        WAREHOUSING = 'warehousing', 'Warehousing / Relocation'
    class Status(models.TextChoices):
        NEW = 'new', 'New'
        REVIEWING = 'reviewing', 'Reviewing'
        APPROVED = 'approved', 'Approved'
        DECLINED = 'declined', 'Declined'

    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='transport_requests')
    transport_mode = models.CharField(max_length=20, choices=TransportMode.choices, default=TransportMode.ROAD)
    pickup_location = models.CharField(max_length=200)
    delivery_location = models.CharField(max_length=200)
    cargo_description = models.TextField()
    requested_date = models.DateField()
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.NEW)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'Request #{self.pk} - {self.customer}'
