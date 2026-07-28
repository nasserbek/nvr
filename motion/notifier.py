"""
===========================================================
Motion Detection Notification Module
Core Version : 1.0
===========================================================
"""

from email.message import EmailMessage
from pathlib import Path
import smtplib
import ssl
import mimetypes

import config


# ---------------------------------------------------------
# Send Email
# ---------------------------------------------------------

def send_email(subject, body, attachment=None):
    """
    Send an email with an optional attachment.

    Returns True on success.
    """

    if not config.EMAIL_ENABLED:
        print("Email notifications disabled.")
        return False

    try:

        msg = EmailMessage()

        msg["Subject"] = subject
        msg["From"] = config.EMAIL_FROM
        msg["To"] = config.EMAIL_TO

        msg.set_content(body)

        # ---------------------------------------------
        # Attachment
        # ---------------------------------------------

        if attachment:

            attachment = Path(attachment)

            if attachment.exists():

                ctype, encoding = mimetypes.guess_type(attachment)

                if ctype is None or encoding is not None:
                    ctype = "application/octet-stream"

                maintype, subtype = ctype.split("/", 1)

                with open(attachment, "rb") as f:

                    msg.add_attachment(
                        f.read(),
                        maintype=maintype,
                        subtype=subtype,
                        filename=attachment.name
                    )

        # ---------------------------------------------
        # SMTP
        # ---------------------------------------------

        context = ssl.create_default_context()

        with smtplib.SMTP(
            config.SMTP_SERVER,
            config.SMTP_PORT
        ) as server:

            server.starttls(context=context)

            server.login(
                config.SMTP_USERNAME,
                config.SMTP_PASSWORD
            )

            server.send_message(msg)

        print("Email sent successfully.")

        return True

    except Exception as e:

        print(f"Email error: {e}")

        return False


# ---------------------------------------------------------
# Test
# ---------------------------------------------------------

if __name__ == "__main__":

    send_email(

        subject="Remote Camera NVR Test",

        body="""
This is a test email from the Motion Detection Module.

If you received this message, SMTP is configured correctly.
"""
    )
