import os
from twilio.rest import Client
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def send_whatsapp_message(body):
    """
    Sends a WhatsApp message via Twilio API.
    Reads credentials and numbers from environment variables.
    Logs the delivery status in the console.
    """
    try:
        account_sid = os.getenv("TWILIO_ACCOUNT_SID")
        auth_token = os.getenv("TWILIO_AUTH_TOKEN")
        from_whatsapp = os.getenv("TWILIO_WHATSAPP_NUMBER")
        to_whatsapp = os.getenv("MY_WHATSAPP_NUMBER")

        if not all([account_sid, auth_token, from_whatsapp, to_whatsapp]):
            raise ValueError("Missing Twilio configuration in environment variables.")

        # Initialize Twilio client
        client = Client(account_sid, auth_token)

        # Send message
        message = client.messages.create(
            from_=from_whatsapp,
            body=body,
            to=to_whatsapp
        )

        print(f"[INFO] WhatsApp message sent successfully. SID: {message.sid}")

    except Exception as e:
        print(f"[ERROR] Failed to send WhatsApp message: {e}")
