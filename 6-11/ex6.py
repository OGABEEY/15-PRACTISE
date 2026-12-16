contacts = {
    "Aziz": "+998901112233",
    "Malika": "+998935554411"
}

def add_contact(name, number):
    contacts[name] = number
    print(f"Added: {name}")

def find_contact(name):
    if name in contacts:
        print(f"{name}: {contacts[name]}")
    else:
        print(f"{name}: Not found")

def show_all():
    print(f"--- All contacts ({len(contacts)}) ---")
    for name, number in contacts.items():
        print(f"{name}: {number}")

add_contact("Dilshod", "+998977778899")
find_contact("Malika")
find_contact("Javlon")
show_all()