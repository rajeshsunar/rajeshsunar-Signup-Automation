import email
import imaplib
import os
import re
import time

GMAIL_ADDRESS = os.environ["GMAIL_ADDRESS"]

def get_otp(sent_to, timeout=90):
    password = os.environ["GMAIL_APP_PASSWORD"]
    end = time.time() + timeout
    while time.time() < end:
        with imaplib.IMAP4_SSL("imap.gmail.com") as mail:
            mail.login(GMAIL_ADDRESS, password)
            mail.select("INBOX")
            _, data = mail.search(None, f'(TO "{sent_to}")')
            ids = data[0].split()
            if ids:
                _, msg_data = mail.fetch(ids[-1], "(RFC822)")
                msg = email.message_from_bytes(msg_data[0][1])
                for part in msg.walk():
                    if part.get_content_type() in ("text/plain", "text/html"):
                        body = part.get_payload(decode=True).decode(errors="ignore")
                        body = re.sub(r"(?s)<style.*?</style>|<[^>]+>", " ", body)
                        match = re.search(r"(?<![#\d])\d{6}(?!\d)", body)
                        if match:
                            return match.group()
        time.sleep(5)
    raise TimeoutError("No OTP email found")