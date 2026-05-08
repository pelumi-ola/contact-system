# Contact Management System
# Features:
# - Add contacts
# - Search contacts by substring
# - Search contacts by exact name using hash table
# - Display contacts forward and backward using doubly linked list

class Contact:
    def __init__(self, name, phone):
        self.name = name
        self.phone = phone


class Node:
    def __init__(self, contact):
        self.contact = contact
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def append(self, contact):
        new_node = Node(contact)

        if self.head is None:
            self.head = self.tail = new_node
        else:
            self.tail.next = new_node
            new_node.prev = self.tail
            self.tail = new_node

    def display_forward(self):
        current = self.head

        if current is None:
            print("No contacts available.")
            return

        print("\nContacts (Forward):")
        while current:
            print(f"{current.contact.name} - {current.contact.phone}")
            current = current.next

    def display_backward(self):
        current = self.tail

        if current is None:
            print("No contacts available.")
            return

        print("\nContacts (Backward):")
        while current:
            print(f"{current.contact.name} - {current.contact.phone}")
            current = current.prev


class ContactManager:
    def __init__(self):
        self.contacts_list = DoublyLinkedList()
        self.contacts_hash = {}  # Hash table using dictionary

    def add_contact(self, name, phone):
        contact = Contact(name, phone)

        # Add to doubly linked list
        self.contacts_list.append(contact)

        # Add to hash table
        self.contacts_hash[name.lower()] = contact

        print("Contact added successfully.")

    def search_by_name(self, name):
        contact = self.contacts_hash.get(name.lower())

        if contact:
            print(f"Found: {contact.name} - {contact.phone}")
        else:
            print("Contact not found.")

    # Naive substring search
    def substring_match(self, text, pattern):
        text = text.lower()
        pattern = pattern.lower()

        n = len(text)
        m = len(pattern)

        for i in range(n - m + 1):
            match = True

            for j in range(m):
                if text[i + j] != pattern[j]:
                    match = False
                    break

            if match:
                return True

        return False

    def search_by_keyword(self, keyword):
        current = self.contacts_list.head
        found = False

        while current:
            if self.substring_match(current.contact.name, keyword):
                print(f"Match found: {current.contact.name} - {current.contact.phone}")
                found = True

            current = current.next

        if not found:
            print("No matching contacts found.")


def menu():
    manager = ContactManager()

    while True:
        print("\n===== Contact Management System =====")
        print("1. Add Contact")
        print("2. Search by Keyword")
        print("3. Search by Exact Name")
        print("4. View All (Forward)")
        print("5. View All (Backward)")
        print("6. Exit")

        choice = input("\nEnter option: ")

        if choice == "1":
            name = input("Name: ")
            phone = input("Phone: ")

            manager.add_contact(name, phone)

        elif choice == "2":
            keyword = input("Search keyword: ")
            manager.search_by_keyword(keyword)

        elif choice == "3":
            name = input("Enter exact name: ")
            manager.search_by_name(name)

        elif choice == "4":
            manager.contacts_list.display_forward()

        elif choice == "5":
            manager.contacts_list.display_backward()

        elif choice == "6":
            print("Exiting program...")
            break

        else:
            print("Invalid option. Please try again.")


# Run the program
menu()