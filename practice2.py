from dataclasses import dataclass
from enum import Enum
from abc import ABC, abstractmethod

class Channel(Enum):
    EMAIL = "EMAIL"
    SMS = "SMS"

@dataclass
class Message:
    to: str
    subject: str
    body: str

class Sender(ABC):
    @abstractmethod
    def send(self, msg: Message)-> None:
        ...

class EmailSender(Sender):
    def send(self, msg: Message) -> None:
        print(f"Sending EMAIL to {msg.to}: {msg.subject} - {msg.body}")

class SmsSender(Sender):
    def send(self, msg: Message) -> None:
        print(f"Sending SMS to {msg.to}: {msg.body}")

class NewSender(EmailSender, SmsSender):
    def send(self, msg: Message):
        print(f"Sending SMS to {msg.to}: {msg.body}")

class NotificationService:
    def __init__(self, sender: Sender):
        self.sender = sender
    
    def notify(self, msg: Message):
        self.sender.send(msg=msg)

if __name__ == "__main__":
    email_sender = EmailSender()
    sms_sender = SmsSender()

    email_service = NotificationService(email_sender)
    sms_service = NotificationService(sms_sender)

    msg1 = Message(to="alice@example.com", subject="Welcome", body="Hello Alice!")
    msg2 = Message(to="9998887777", subject="", body="OTP: 123456")

    email_service.notify(msg1)
    sms_service.notify(msg2)