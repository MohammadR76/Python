import csv

contacts = []


def save_contacts():
    with open("address_book.txt", "w", newline="") as file:
        header_name = ["Name", "Phone", "Email", 'Address']
        writer = csv.DictWriter(file, fieldnames=header_name)

        writer.writeheader()
        writer.writerows(contacts)


def open_file():
    try:
        with open("address_book.txt", "r") as file:
            lines = csv.DictReader(file)
            for line in lines:
                contacts.append(line)
    except FileNotFoundError:
        print("This file does not exist")


def view_contacts():
    print("Your Address Book:")
    for contact in contacts:
        print(f"Name : {contact['Name']}")
        print(f"Phone : {contact['Phone']}")
        print(f"Email : {contact['Email']}")
        print(f"Address : {contact['Address']}")
        print("-" * 30)


def add_contacts():
    print("Add new contacts:")
    name = input("Name: ")
    phone = input("Phone: ")
    email = input("Email: ")
    address = input("Address:")

    if not phone.isdigit():
        raise ValueError("Phone Number must be numeric.")

    contact = {"Name": name, "Phone": phone, "Email": email, "Address": address}
    contacts.append(contact)
    save_contacts()
    print(f"{name} has been added to your address book")


def update_contact():
    print("Update a Contact")
    phone = input("Enter the phone number of the contact to update: ")
    for contact in contacts:
        if contact["Phone"] == phone:
            print(f"Current Details for {contact['Name']}")
            print(f"Name : {contact['Name']}")
            print(f"Phone : {contact['Phone']}")
            print(f"Email : {contact['Email']}")
            print(f"Address : {contact['Address']}")
            print("-" * 30)

            new_name = input("New name (press Entre to keep current): ").strip()
            new_email = input("New Email (press Entre to keep current): ").strip()
            new_address = input("New Address (press Entre to keep current): ").strip()

            if new_name:
                contact["Name"] = new_name
            elif new_email:
                contact["Email"] = new_email
            elif new_address:
                contact["Address"] = new_address

            save_contacts()
            print(f"Contact detail for {contact['Name']} have been updated")
            return
    print("Contact not found.")


def delete_contact():
    print("Delete a Contact")
    phone = input("Enter the phone number of the contact to delete: ")

    if not phone.isdigit():
        raise ValueError("Phone Number must be numeric.")

    for contact in contacts:
        if contact["Phone"] == phone:
            delete_name = contact["Name"]
            contacts.remove(contact)
            save_contacts()
            print(f"{delete_name} has been deleted from your address book.")
            return


open_file()

while True:
    try:
        print("Address Book Menu: ")
        print("1. Add Contact")
        print("2. view Contacts")
        print("3. Update Contact")
        print("4. Delete Contact")
        print("5. Exit")

        choice = int(input("Enter your choice (1/2/3/4/5): "))

        if choice == 1:
            add_contacts()
        elif choice == 2:
            view_contacts()
        elif choice == 3:
            update_contact()
        elif choice == 4:
            delete_contact()
        elif choice == 5:
            print("Goodbye")
            exit()
    except Exception as e:
        print(f"Error : {e}")
