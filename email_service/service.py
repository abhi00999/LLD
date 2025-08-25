from typing import Dict
from provider import Provider
from provider import Plivo, SNS
from .email import Email

_dict: Dict[str, Provider] = {"plivo": Plivo(), "sns" : SNS()}
_dictRateLimit: Dict[str, int] = {"plivo": 300, "sns" : 500}

class EmailService:
    def __init__(self, provider: str):
        self.name = provider
        self.provider = _dict.get(provider)
        if not self.provider:
            raise Exception("provider not registered")
    
    def send_email(self, email: Email):
        send_mail = self.provider.send_mail(email)
        print("mail sent")