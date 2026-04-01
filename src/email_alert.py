import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
from dotenv import load_dotenv
import os
load_dotenv()

# 🔒 Replace with your credentials
SENDER_EMAIL =os.getenv("EMAIL_USER")
APP_PASSWORD = os.getenv("EMAIL_PASS")
RECEIVER_EMAIL = os.getenv("EMAIL_USER")

def send_alert(ip, uri, score):
    subject = "🚨 SentinelLog Security Alert"

    body = f"""
SentinelLog Intrusion Alert

Time: {datetime.now()}
Attacker IP: {ip}
Malicious URI: {uri}
Risk Score: {score:.6f}

Action Taken: IP Blocked

Please review server logs immediately.
"""

    msg = MIMEMultipart()
    msg["From"] = SENDER_EMAIL
    msg["To"] = RECEIVER_EMAIL
    msg["Subject"] = subject

    msg.attach(MIMEText(body, "plain"))

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(SENDER_EMAIL, APP_PASSWORD)
        server.send_message(msg)
        server.quit()

        print("📧 Email alert sent successfully.\n")

    except Exception as e:
        print("❌ Email sending failed:", e)