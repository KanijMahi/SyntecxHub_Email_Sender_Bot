#Email Sender Bot
import smtplib
import csv
import time
import logging
from email.message import EmailMessage
from pathlib import Path

# ================= CONFIG ==================
EMAIL_ADDRESS = "your_email@gmail.com"
APP_PASSWORD = "your_gmail_app_password"
ATTACHMENT_PATH = "report.pdf"
CSV_FILE = "recipients.csv"
RETRY_COUNT = 3
# ==========================================

# Logging setup
logging.basicConfig(
    filename="email_log.txt",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Create Email
def create_email(name, recipient_email):
    msg = EmailMessage()
    msg["From"] = EMAIL_ADDRESS
    msg["To"] = recipient_email
    msg["Subject"] = "Monthly Report"

    # Personalized Message
    msg.set_content(f"""
Hello {name},

Please find the attached report.

Best regards,
Mahi
""")

    # Attach file
    file_path = Path(ATTACHMENT_PATH)
    with open(file_path, "rb") as f:
        msg.add_attachment(
            f.read(),
            maintype="application",
            subtype="octet-stream",
            filename=file_path.name
        )

    return msg


# Send Email with Retry
def send_email(msg, recipient_email):
    for attempt in range(RETRY_COUNT):
        try:
            with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
                server.login(EMAIL_ADDRESS, APP_PASSWORD)
                server.send_message(msg)

            logging.info(f"Email sent to {recipient_email}")
            print(f"Sent to {recipient_email}")
            return

        except Exception as e:
            logging.error(f"Failed to send to {recipient_email}: {e}")
            print(f"Attempt {attempt+1} failed for {recipient_email}")
            time.sleep(3)

    print(f"Giving up on {recipient_email}")


# Read CSV and Send Emails
def main():
    with open(CSV_FILE, newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            name = row["name"]
            email = row["email"]

            msg = create_email(name, email)
            send_email(msg, email)


if __name__ == "__main__":
    main()