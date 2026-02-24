from datetime import datetime

contacts = []

menu_items = (
    "Add Contact",
    "View All Contacts",
    "Search Contact",
    "Edit Contact",
    "Delete Contact",
    "Exit"
)

def display_menu():
    """Displays the menu options."""
    print("\n=== Contact Manager Menu ===")
    for idx, item in enumerate(menu_items, 1):
        print(f"{idx}. {item}")

def main():
    """Main contact manager loop."""
    
    while True:
        print("\n" + "="*60)
        print("📱 Simple Command-Line Contact Manager")
        print("="*60)
    
        # print("=== Simple Command-Line Contact Manager ===\n")
        
        display_menu()
        
        choice = input(f"Enter your choice (1-{len(menu_items)}): ").strip()

        match choice:
            case '1':
                # print("You chose to add a contact.")
                add_contact()
            case '2':
                view_contacts()
            case '3':
                search_term = input("Enter name, phone, or email to search: ").strip()
                search_contact(search_term)
            case '4':
                # print("You chose to edit a contact.")
                edit_contact
            case '5':
                # print("You chose to delete a contact.")
                id_str = input("Enter the contact ID to delete: ").strip()
                delete_contact(id_str)
            case '6':
                # print("Exiting the contact manager. Goodbye!")
                print("👋 Thank you for using Phone Book CLI. Goodbye!")
                break
            case _:
                print("❌ Invalid choice. Please enter a number between 1 and 6.")
        

        # while True:
        #     name = input("Enter contact name (or 'exit' to quit): ").strip()
        #     if name.lower() == 'exit':
        #         break
        #     if not name:
        #         print("Name cannot be empty. Please try again.")
        #         continue
        #     phone = input("Enter phone number: ").strip()
        #     if not phone:
        #         print("Phone number cannot be empty. Please try again.")
        #         continue
        #     contacts[name] = phone
        #     print(f"Contact '{name}' added with phone number '{phone}'.\n")
        # print("\nYour Contacts:")
        # for name, phone in contacts.items():
        #     print(f"{name}: {phone}")
        # print("\nThanks for using the contact manager. Goodbye!")   
    
# added_= datetime.now().strftime("%Y-%m-%d %H:%M:%S")
# added_= datetime.now().strftime("%Y-%m-%d")
# print(f"Contact manager started at {added_}")

def add_contact():
    """Adds a new contact to the contacts list."""
    name = input("Enter contact name: ").strip()
    phone = input("Enter phone number: ").strip()
    email = input("Enter email (optional): ").strip()
    address = input("Enter address (optional): ").strip() or None
    notes = input("Enter notes (optional): ").strip() or None
    added = datetime.now().strftime("%Y-%m-%d")
    
    if name and phone:
        contacts.append([name, phone, email, address, notes, added])
        print(f"Contact '{name}' added successfully.")
    else:
        print("Name and phone number cannot be empty.") 


# def view_contacts():
#     """Displays all contacts."""
#     if contacts:
#         print("\n=== All Contacts ===")
#         for idx, (name, phone) in enumerate(contacts, 1):
#             print(f"{idx}. {name}: {phone}")
#     else:
#         print("No contacts found.") 
        
def view_contacts():
    """Display all contacts"""
    if not contacts:
        print("📭 No contacts found.")
        return
    
    print("\n" + "="*80)
    print("📱 CONTACT LIST")
    print("="*80)
    print(f"{'No.':<3} {'Name':<20} {'Phone':<15} {'Email':<20} {'Added':<10}")
    print("-"*80)
    for i, contact in enumerate(contacts, 1):
        
        # Contact structure: [name, phone, email, address, notes, timestamp]
        name = contact[0]
        phone = contact[1]
        email = contact[2] if contact[2] else ""
        added = contact[5]
        print(f"{i:<3} {name:<20} {phone:<15} {email:<20} {added[:10]}")

# def search_contact():
#     """Searches for a contact by name."""
#     query = input("Enter name to search: ").strip().lower()
#     found = False
#     for name, phone in contacts:
#         if query in name.lower():
#             print(f"Found: {name}: {phone}")
#             found = True
#     if not found:
#         print("No matching contacts found.")            

def search_contact(search_term):
    """Search for contacts by name, phone, or email"""
    results = []
    search_term = search_term.lower()
    
    for contact in contacts:
        # Safe access with check for None
        c_name = contact[0].lower()
        c_phone = contact[1].lower()
        c_email = contact[2].lower() if contact[2] else ""
        if (search_term in c_name or
                search_term in c_phone or
                search_term in c_email):
            results.append(contact)

    if not results:
        print("🔍 No contacts found matching your search.")
        return
    print("\n" + "="*80)
    print("📱 SEARCH RESULTS")
    print("="*80)
    print(f"{'No.':<3} {'Name':<20} {'Phone':<15} {'Email':<20}")
    print("-"*80)
    for i, contact in enumerate(results, 1):
        email = contact[2] if contact[2] else ""
        print(f"{i:<3} {contact[0]:<20} {contact[1]:<15} {email:<20}")
        
def edit_contact():
    """Edits an existing contact."""
    name = input("Enter the name of the contact to edit: ").strip()
    for idx, (contact_name, phone) in enumerate(contacts):
        if contact_name.lower() == name.lower():
            new_name = input(f"Enter new name (or press Enter to keep '{contact_name}'): ").strip()
            new_phone = input(f"Enter new phone number (or press Enter to keep '{phone}'): ").strip()
            contacts[idx] = [new_name or contact_name, new_phone or phone]
            print(f"Contact '{contact_name}' updated successfully.")
            return
    print("Contact not found.")     

# def delete_contact():
#     """Deletes a contact by name."""
#     name = input("Enter the name of the contact to delete: ").strip()
#     for idx, (contact_name, phone) in enumerate(contacts):
#         if contact_name.lower() == name.lower():
#             del contacts[idx]
#             print(f"Contact '{contact_name}' deleted successfully.")
#             return
#     print("Contact not found.") 

def delete_contact(contact_id_str):
    """Delete a contact by ID"""
    if not contacts:
        print("❌ No contacts to delete.")
        return
    try:
        contact_id = int(contact_id_str)
        if contact_id < 1 or contact_id > len(contacts):
            print("❌ Invalid contact ID.")
            return
    except ValueError:
        print("❌ Please enter a valid number.")
        return
    
    deleted_contact = contacts.pop(contact_id - 1)
    # save_contacts_to_disk()
    print(f"🗑 Contact '{deleted_contact[0]}' deleted successfully!")


main()
# __main__ guard not needed since this is a simple script meant to be run directly.