class Contact:
    def __init__(self, name, number,email):
        self.name = name
        self.number = number
        self.email = email


    def show(self):
      print(f'name: { self.name}, phone: {self.number },  email{ self.email}')


contact1 = Contact("Оля", "+380434784", "olya@gmail.com")
contact2 = Contact("Марко", "+380367348", "marko@gmail.com")
contact3 = Contact("Іван", "+3805476093", "ivan@gmail.com")

contacts = []


contacts.append(contact1)
contacts.append(contact2)
contacts.append(contact3)


print("contacts:")
for contact in contacts:
    contact.show()


