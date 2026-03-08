from django.core.mail import send_mail
from django.utils import timezone

class NotificationService:
    def send_email(self, notification):
        try:
            send_mail(
                subject=notification.subject,
                message=notification.message,
                from_email=None,
                recipient_list=[notification.recipients],
                fail_silently=False,
            )
            notification.status = 'SENT'
            notification.sent_at = timezone.now()
            notification.save()

        except Exception as e:
            notification.status = 'FAILED'
            notification.retry_count += 1
            notification.save()
            print(f"Emailed failed: {e}")

    def process_notification(self, notification):
        if notification.type == 'EMAIL':
            self.send_email(notification)
        elif notification.type == 'SMS':
            pass
        elif notification.type == 'PUSH':
            pass