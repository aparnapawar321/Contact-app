import csv
import json
import xml.etree.ElementTree as ET
import os


# ------------------------------
# CONTACT CLASS (DATA MODEL)
# ------------------------------
class Contact:
    def __init__(self, name, phone, email):
        self.name = name
        self.phone = phone
        self.email = email

    def to_dict(self):
        return {"name": self.name, "phone": self.phone, "email": self.email}


# ------------------------------
# CSV HANDLING FUNCTIONS
# ------------------------------
def save_to_csv(filename, contacts):
    with open(filename, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["name", "phone", "email"])
        writer.writeheader()
        writer.writerows([c.to_dict() for c in contacts])
    print("\n✅ Contacts saved to CSV successfully.")


def load_from_csv(filename):
    contacts = []
    if not os.path.exists(filename):
        return contacts

    with open(filename, "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            contacts.append(Contact(row["name"], row["phone"], row["email"]))
    return contacts


# ------------------------------
# JSON HANDLING FUNCTIONS
# ------------------------------
def save_to_json(filename, contacts):
    with open(filename, "w") as file:
        json.dump([c.to_dict() for c in contacts], file, indent=4)
    print("\n✅ Contacts saved to JSON successfully.")


def load_from_json(filename):
    contacts = []
    if not os.path.exists(filename):
        return contacts

    with open(filename, "r") as file:
        data = json.load(file)
        for item in data:
            contacts.append(Contact(item["name"], item["phone"], item["email"]))
    return contacts


# ------------------------------
# XML HANDLING FUNCTIONS
# ------------------------------
def save_to_xml(filename, contacts):
    root = ET.Element("Contacts")

    for c in contacts:
        person = ET.SubElement(root, "Contact")
        ET.SubElement(person, "name").text = c.name
        ET.SubElement(person, "phone").text = c.phone
        ET.SubElement(person, "email").text = c.email

    tree = ET.ElementTree(root)
    tree.write(filename)
    print("\n✅ Contacts saved to XML successfully.")


def load_from_xml(filename):
    contacts = []
    if not os.path.exists(filename):
        return contacts

    tree = ET.parse(filename)
    root = tree.getroot()

    for person in root.findall("Contact"):
        name = person.find("name").text
        phone = person.find("phone").text
        email = person.find("email").text
        contacts.append(Contact(name, phone, email))

    return contacts


# ------------------------------
# MAIN APP LOGIC
# ------------------------------
def display_contacts(contacts):
    if not contacts:
        print("\n📭 No contacts available.")
        return

    print("\n📒 Contact List:")
    for c in contacts:
        print(f" • {c.name} | {c.phone} | {c.email}")


def main_menu():
    print("\n====================")
    print("  CONTACTS MANAGER")
    print("====================")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Save Contacts")
    print("4. Load Contacts")
    print("5. Exit")
    return input("Enter choice: ")


def save_menu():
    print("\nSave as:")
    print("1. CSV")
    print("2. JSON")
    print("3. XML")
    return input("Enter choice: ")


def load_menu():
    print("\nLoad from:")
    print("1. CSV")
    print("2. JSON")
    print("3. XML")
    return input("Enter choice: ")


def run_app():
    contacts = []

    while True:
        choice = main_menu()

        # Add Contact
        if choice == "1":
            name = input("Name: ")
            phone = input("Phone: ")
            email = input("Email: ")
            contacts.append(Contact(name, phone, email))
            print("\n✅ Contact added.")

        # View Contacts
        elif choice == "2":
            display_contacts(contacts)

        # Save Contacts
        elif choice == "3":
            option = save_menu()

            if option == "1":
                save_to_csv("contacts.csv", contacts)
            elif option == "2":
                save_to_json("contacts.json", contacts)
            elif option == "3":
                save_to_xml("contacts.xml", contacts)

        # Load Contacts
        elif choice == "4":
            option = load_menu()

            if option == "1":
                contacts = load_from_csv("contacts.csv")
                print("\n📥 Loaded contacts from CSV.")
            elif option == "2":
                contacts = load_from_json("contacts.json")
                print("\n📥 Loaded contacts from JSON.")
            elif option == "3":
                contacts = load_from_xml("contacts.xml")
                print("\n📥 Loaded contacts from XML.")

        # Exit
        elif choice == "5":
            print("\n👋 Exiting Contacts App.")
            break

        else:
            print("\n❌ Invalid choice. Try again.")


# Run the app
run_app()
