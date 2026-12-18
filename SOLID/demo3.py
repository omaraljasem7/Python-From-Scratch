from abc import ABC,abstractmethod

class Notification (ABC):
    @abstractmethod
    def notify(self,message):
        pass

class Email(Notification):
    def __init__(self,email):
        self.email=email

    def notify(self,message):
        print(f'Send {message} to {self.email}')



class SMS(Notification):

    def __init__(self,phone):
        self.phone=phone

    def notify(self,message):
        print(f'Send {message} to {self.phone}')


class Contact():
    def __init__(self,name,email,phone):
        self.name=name
        self.email=email 
        self.phone=phone


class NotificationManger:
    def __init__(self,notification):
        self.notification=notification

    def send(self,message):
        self.notification.notify(message)



c = Contact('John Doe', 'john@test.com', '(408)-888-9999')

emailNot=Email(c.email)

notManagerEmail=NotificationManger(emailNot)
notManagerEmail.send('Hey')

phoneNot=SMS(c.phone)
notManagerPhone=NotificationManger(phoneNot)
notManagerPhone.send('Hi John')



# SMS benutzen
# Send "Hello John" to (408)-888-9999


# Send "Hi John" to john@test.com