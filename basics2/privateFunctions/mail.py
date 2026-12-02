def send(email,messsage):
    print(f"Sending {messsage} to {email}")


def _attach_file(filename):
    print(f"Attach {filename} to the message")


if __name__ == '__main__':
    send('test@gmail.com','Hey, How are you?')
    _attach_file('card.pdf')