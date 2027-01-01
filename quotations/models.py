from django.db import models
from transport_requests.models import TransportRequest


class Quotation(models.Model):
    class Status(models.TextChoices):
        PENDING = 'pending', 'Pending'
        ACCEPTED = 'accepted', 'Accepted'
        REJECTED = 'rejected', 'Rejected'
        EXPIRED = 'expired', 'Expired'

    transport_request = models.OneToOneField(TransportRequest, on_delete=models.CASCADE, related_name='quotation')
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    valid_until = models.DateField()
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'Quotation #{self.pk}'
