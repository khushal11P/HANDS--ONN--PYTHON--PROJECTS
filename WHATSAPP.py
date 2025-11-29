from twilio.rest import Client

account_sid = "YOUR_ACCOUNT_SID"
auth_token = "YOUR_AUTH_TOKEN"

client = Client(account_sid, auth_token)

from_whatsapp = "whatsapp:+14155238886"
to_whatsapp = "whatsapp:+91XXXXXXXXXX"

message_text = "Hello! This is an automated WhatsApp message."

message = client.messages.create(body=message_text, from_=from_whatsapp, to=to_whatsapp)

print("Message SID:", message.sid)
