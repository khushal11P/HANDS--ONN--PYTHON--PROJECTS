import smtplib
import ssl
from email.message import EmailMessage

EMAIL = "khushal005singhparihar@gmail.com"
APP_PASSWORD = ""
RECEIVER = "sharma16kartikey@gmail.com"
msg = EmailMessage()
msg["From"] = EMAIL
msg["To"] = RECEIVER
msg["Subject"] = "Helllo from Khushal........"
msg.set_content("This Email was shared by python code........")
context = ssl.create_default_context()
with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as server:
    server.login(EMAIL, APP_PASSWORD)
    server.send_message(msg)
