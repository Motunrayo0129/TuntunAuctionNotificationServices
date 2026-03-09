import logging
from django.core.mail import send_mail
from django.utils import timezone

logger = logging.getLogger(__name__)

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
            logger.info(f"Email sent to {notification.recipients}")

        except Exception as e:
            notification.status = 'FAILED'
            notification.retry_count += 1
            notification.save()
            logger.error(f"Email failed: {e}")

    def send_sms(self, notification):
        logger.info(f"SMS placeholder - would send to {notification.recipients}: {notification.message}")
        notification.status = 'SENT'
        notification.sent_at = timezone.now()
        notification.save()

    def send_push(self, notification):
        logger.info(f"Push placeholder - would send to {notification.recipients}: {notification.message}")
        notification.status = 'SENT'
        notification.sent_at = timezone.now()
        notification.save()

    def process_notification(self, notification):
        if notification.type == 'EMAIL':
            self.send_email(notification)
        elif notification.type == 'SMS':
            self.send_sms(notification)
        elif notification.type == 'PUSH':
            self.send_push(notification)