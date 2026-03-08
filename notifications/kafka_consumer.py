from kafka import KafkaConsumer
import json
import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "NotificationService.settings")
django.setup()

from notifications.models import Notification
from notifications.services import NotificationService

consumer = KafkaConsumer(
    'user-registered',
    bootstrap_servers=['localhost:9092'],
    auto_offset_reset='earliest',
    enable_auto_commit=True,
    group_id='user',
    value_deserializer=lambda x: json.loads(x.decode('utf-8')),
)

service = NotificationService()
print("Kafka consumer started, waiting for messages...")

for message in consumer:
    data = message.value
    full_name = data.get('fullname') or "User"

    notification = Notification.objects.create(
        user_id=data['userId'],
        type='EMAIL',
        status='PENDING',
        subject='Verify Your Email',
        message=f"Hello {full_name},\n\nYour verification code is: {data['verificationCode']}\n\nThis code will expire soon.\n\nIf you did not register, please ignore this email.",
        recipients=data['email']
    )

    service.send_email(notification)
    notification.status = "SENT"
    notification.save()
    print(f"Email sent to {notification.recipients} and notification marked as SENT")