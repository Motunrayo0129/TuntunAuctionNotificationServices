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
print("Login Kafka consumer started, waiting for messages...")

for message in consumer:
    data = message.value
    event_type = data.get('eventType')
    email = data.get('email')
    full_name = data.get('fullname') or "User"
    timestamp = data.get('timestamp')

    print(f"Received event: {event_type} for {email}")

    if event_type == 'LOGIN_SUCCESS':
        # ✅ Email notification
        email_notification = Notification.objects.create(
            user_id=0,
            type='EMAIL',
            status='PENDING',
            subject='Successful Login to TuntunAuction',
            message=f"Hello {full_name},\n\n"
                    f"You successfully logged in to your TuntunAuction account at {timestamp}.\n\n"
                    f"If this wasn't you, please reset your password immediately.\n\n"
                    f"Thank you,\nTuntunAuction Team",
            recipients=email
        )
        service.send_email(email_notification)
        print(f"Login success email sent to {email}")

        sms_notification = Notification.objects.create(
            user_id=0,
            type='SMS',
            status='PENDING',
            subject=None,
            message=f"TuntunAuction: Successful login detected at {timestamp}. Not you? Reset your password immediately.",
            recipients=data.get('phoneNo', '')
        )
        service.process_notification(sms_notification)

        push_notification = Notification.objects.create(
            user_id=0,
            type='PUSH',
            status='PENDING',
            subject='Login Successful',
            message=f"You just logged in to TuntunAuction at {timestamp}.",
            recipients=email
        )
        service.process_notification(push_notification)

    elif event_type == 'LOGIN_FAILED':
        email_notification = Notification.objects.create(
            user_id=0,
            type='EMAIL',
            status='PENDING',
            subject='Failed Login Attempt - TuntunAuction',
            message=f"Hello,\n\n"
                    f"A failed login attempt was made on your TuntunAuction account at {timestamp}.\n\n"
                    f"If this wasn't you, please secure your account immediately.\n\n"
                    f"Thank you,\nTuntunAuction Team",
            recipients=email
        )
        service.send_email(email_notification)
        print(f"Login failed email sent to {email}")