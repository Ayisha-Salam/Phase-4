import json

contacts = []
filename = "contacts.json"

#  Load contacts from file 
def load_contacts():
    global contacts
    try:
        with open(filename, "r") as file:
            contacts = json.load(file)
    except FileNotFoundError:
        contacts = []

# Save contacts to file 
def save_contacts():
    with open(filename, "w") as file:
        json.dump(contacts, file, indent=4)

#  Add new contact 
def add_new_contact():
    name = input("Enter contact name: ")

    while True:
        phone = input("Enter phone number: ")
        if phone.isdigit():
            break
        else:
            print("Phone number is not valid")

    email = input("Enter email address: ")

    contact_dic = {
        "name": name,
        "phone": phone,
        "email": email
    }

    contacts.append(contact_dic)
    print("Contact added successfully")

#  View all contacts
def view_all_contacts():
    if not contacts:
        print("No contacts added")
    else:
        print("\nSaved contacts:")
        for contact in contacts:
            print("Name :", contact["name"])
            print("Phone:", contact["phone"])
            print("Email:", contact["email"])
            print()

# Search contact 
def search_contact():
    name = input("Enter name to search: ").lower()

    for contact in contacts:
        if contact["name"].lower() == name:
            print("\nContact Found")
            print("Name :", contact["name"])
            print("Phone:", contact["phone"])
            print("Email:", contact["email"])
            return

    print("Contact not found")

# Delete contact
def delete_contact():
    name = input("Enter name to delete: ").lower()

    for contact in contacts:
        if contact["name"].lower() == name:
            contacts.remove(contact)
            print("Contact deleted successfully")
            return

    print("Contact not found")

# Main Program
load_contacts()

while True:
    print("\nContact Book Menu")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_new_contact()
    elif choice == "2":
        view_all_contacts()
    elif choice == "3":
        search_contact()
    elif choice == "4":
        delete_contact()
    elif choice == "5":
        save_contacts()
        print("Contacts saved. Exiting program.")
        break
    else:
        print("Invalid choice")
