import time
import config
import blynknotifier

from notifier import send_email
from telegramnotifier import send_telegram_alert
from enums import NotifyTarget
import time




def notify(targets, subject, message, image_path=None):
    """
    Send one or more notifications.
    """

    # Always convert to a list
    if targets == NotifyTarget.ALL:
        targets = [
            NotifyTarget.EMAIL,
            NotifyTarget.BLYNK,
            NotifyTarget.TELEGRAM,
        ]
    elif not isinstance(targets, list):
        targets = [targets]

    # ---------------------------------------------------------
    # Email
    # ---------------------------------------------------------
    
    if NotifyTarget.EMAIL in targets:
        try:
            send_email(
                subject=subject,
                body=message,
                attachment=image_path
            )
            print("Email sent")

        except Exception as e:
            print("Email failed:", e)

    # ---------------------------------------------------------
    # Blynk Terminal
    # ---------------------------------------------------------
    
    if NotifyTarget.BLYNK in targets:
        try:
            if config.BLYNK_ENABLED:
                blynknotifier.send_terminal_alert(config.DETECTOR_NAME,message)
                print("Blynk sent")

        except Exception as e:
            print("Blynk failed:", e)

    # ---------------------------------------------------------
    # Telegram
    # ---------------------------------------------------------
    
    if NotifyTarget.TELEGRAM in targets:
        try:
            send_telegram_alert(f"🚨 {message}\n{time.strftime('%Y-%m-%d %H:%M')}",image_path)
            print("Telegram sent")

        except Exception as e:
            print("Telegram failed:", e)