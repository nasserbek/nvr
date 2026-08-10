import requests
import logging
import config
import traceback

def send_telegram_alert(message, image_path=None):

    if not config.TELEGRAM_ENABLED:
        return

    url = f"https://api.telegram.org/bot{config.TELEGRAM_TOKEN}"

    try:

        if image_path:

            with open(image_path, "rb") as photo:

                r = requests.post(
                    url + "/sendPhoto",
                    data={
                        "chat_id": config.TELEGRAM_CHAT_ID,
                        "caption": message
                    },
                    files={
                        "photo": photo
                    },
                    timeout=10
                )

        else:

            r = requests.post(
                url + "/sendMessage",
                data={
                    "chat_id": config.TELEGRAM_CHAT_ID,
                    "text": message
                },
                timeout=10
            )


        print("Telegram API response:")
        print(r.text)


        if r.ok:
            logging.info("Telegram notification sent")
        else:
            logging.error(
                f"Telegram rejected request: {r.status_code} {r.text}"
            )


    except Exception as e:

        logging.error(f"Telegram error: {e}")
