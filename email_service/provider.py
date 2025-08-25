from abc import ABC, abstractmethod

class Provider(ABC):
    @abstractmethod
    def send_mail(self):
        pass

class Plivo(Provider):
    def send_mail(self):
        print("mail sent via plivo")
    
class SNS(Provider):
    def send_mail(self):
        print("mail sent via SNS")
