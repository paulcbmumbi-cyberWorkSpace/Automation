import os
import smtplib
from email.message import EmailMessage
from email.utils import formataddr

# Email configuration
address = os.getenv("EMAIL_USER")
password = os.getenv("EMAIL_PASS")
if not address or not password:
    raise RuntimeError(
        "EMAIL_USER or EMAIL_PASS environment variables not set"
    )

# Load recipients
try:
    with open("recipients.txt", "r", encoding="utf-8") as fp:
        recipients = [line.strip() for line in fp if line.strip()]
except FileNotFoundError:
    raise RuntimeError("recipients.txt not found — check the file path")

if not recipients:
    raise RuntimeError("recipients.txt is empty — no one to send to")

# Create the email
msg = EmailMessage()
msg["Subject"] = "Monthly Report - June 2026"
msg["From"] = formataddr(("Paul Chola Bwembya Mumbi", address))
msg["To"] = address  # send to yourself, keeps recipients private
msg["Bcc"] = ", ".join(recipients)
msg.set_content(
    "Hi,\n\nPlease find attached the report for June 2026.\n\nBests,\nPaul C B Mumbi"
)

# Attach the PDF
try:
    with open("monthly_report.pdf", "rb") as file:
        file_data = file.read()
        msg.add_attachment(
            file_data,
            maintype="application",
            subtype="pdf",
            filename="monthly_report.pdf"
        )
except FileNotFoundError:
    raise RuntimeError("monthly_report.pdf not found — check the file path")

# Send the email
try:
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(address, password)
        # from_addr/to_addrs override the To/Bcc headers for actual delivery
        smtp.send_message(msg, from_addr=address, to_addrs=recipients)
        
    print(f"Sent to {len(recipients)} recipient(s) successfully.")
except smtplib.SMTPAuthenticationError:
    raise RuntimeError("Login failed — check EMAIL_USER/EMAIL_PASS (Gmail needs an App Password)")
except smtplib.SMTPException as e:
    raise RuntimeError(f"Failed to send email: {e}")