import os

class SmsGateway:
    def __init__(self):
        self.provider = os.environ.get('SMS_PROVIDER', 'twilio')
        # Twilio env vars expected if using Twilio
        self.account_sid = os.environ.get('TWILIO_ACCOUNT_SID')
        self.auth_token = os.environ.get('TWILIO_AUTH_TOKEN')
        self.from_number = os.environ.get('TWILIO_FROM')

        # lazy import Twilio only when used
        self.client = None
        if self.provider == 'twilio' and self.account_sid and self.auth_token:
            try:
                from twilio.rest import Client
                self.client = Client(self.account_sid, self.auth_token)
            except Exception:
                self.client = None

    def send_sms(self, to_number: str, message: str, lang: str='en') -> str:
        if not self.client:
            # Log fallback - in production, push to local SMPP gateway or queue
            print('Twilio client not configured. SMS not sent. Would send to', to_number, 'message:', message)
            return 'demo-sid'
        msg = self.client.messages.create(body=message, from_=self.from_number, to=to_number)
        return msg.sid
