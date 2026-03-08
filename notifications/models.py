import uuid

from django.db import models

# Create your models here.

class Notification(models.Model):
    TYPE_CHOICES = [
        ('EMAIL', 'Email'),
        ('SMS', 'SMS'),
        ('PUSH', 'Push'),
    ]

    STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('SENT', 'Sent'),
        ('FAILED', 'Failed'),
    ]

    user_id = models.BigIntegerField()
    type = models.CharField(max_length=20, choices=TYPE_CHOICES)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)
    subject = models.TextField(max_length=500, blank=True, null=True)
    message = models.TextField(max_length=500, blank=True, null=True)
    recipients = models.TextField(max_length=500)
    retry_count = models.IntegerField(default=0)
    sent_at = models.DateTimeField(blank=True, null=True )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.type} - {self.subject} -{self.recipients} - {self.status}"