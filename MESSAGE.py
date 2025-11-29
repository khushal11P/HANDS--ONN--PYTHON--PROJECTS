from twilio.rest import Client

ACCOUNT_SID = ""
AUTH_TOKEN = "PLACE_YOUR_TOKEN"
TWILIO_NUMBER = ""
RECEIVER_NUMBER = ""
Client = Client(ACCOUNT_SID, AUTH_TOKEN)
message = Client.messages.create(
    body="Hello I am Python", from_=TWILIO_NUMBER, to=RECEIVER_NUMBER
)
