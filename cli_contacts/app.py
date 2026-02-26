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
def normalize(name: str):
    return name.strip().lower()

def get_field(field):
    """Gets non-empty field from user."""
    while True:
        result = input(f"Enter {field}: ")
        if result:
            return normalize(result)
        print(f"❌ {field.title()} cannot be empty.")

def get_optional_field(field):
    """Gets optional field from user."""
    result = input(f"Enter {field} (optional): ")
    return normalize(result) or None

def get_updated_field(field, current, optional=False):
    """Gets field for updating an existing contact."""
    prompt = f"{field} [{current}]: "
    value = input(prompt).strip()
    if not value:
        return current
    if optional:
        return value or None
    return value

def add_contact():
    """Adds a new contact to the contacts list."""
    # name = input("Enter contact name: ").strip()
    # phone = input("Enter phone number: ").strip()
    # email = input("Enter email (optional): ").strip()
    # address = input("Enter address (optional): ").strip() or None
    # notes = input("Enter notes (optional): ").strip() or None
    # added = datetime.now().strftime("%Y-%m-%d")
    
    name = get_field("name")
    phone = get_field("phone number")
    email = get_field("email")
    address = get_optional_field("address")
    notes = get_optional_field("notes")
    added = datetime.now().strftime("%Y-%m-%d")
    
    if name and phone:
        contacts.append([name, phone, email, address, notes, added])
        print(f"Contact '{name}' added successfully.")
    else:
        print("Name and phone number cannot be empty.") 

       
# def view_contacts():
#     """Display all contacts"""
#     if not contacts:
#         print("📭 No contacts found.")
#         return
    
#     print("\n" + "="*80)
#     print("📱 CONTACT LIST")
#     print("="*80)
#     print(f"{'No.':<3} {'Name':<20} {'Phone':<15} {'Email':<20} {'Added':<10}")
#     print("-"*80)
#     for i, contact in enumerate(contacts, 1):
#         name = contact[0]
#         phone = contact[1]
#         email = contact[2] if contact[2] else ""
#         added = contact[5]
#         print(f"{i:<3} {name:<20} {phone:<15} {email:<20} {added[:10]}")

def data_table(contacts, title):

    print("\n" + "="*80)
    print(f"📱 {title.upper()}")
    print("="*80)
    print(f"{'No.':<3} {'Name':<20} {'Phone':<15} {'Email':<20} {'Added':<10}")
    print("-"*80)
        
    for i, contact in enumerate(contacts, 1):
        name = contact[0]
        phone = contact[1]
        email = contact[2]
        added = contact[5]

        print(f"{i:<3} {name:<20} {phone:<15} {email:<20} {added[:10]}")

def view_contacts():
    """Display all contacts"""
    if not contacts:
        print("📭 No contacts found.")
        return
    data_table(contacts, 'contact list')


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
    
    data_table(results, 'SEARCH RESULTS')
    # print("\n" + "="*80)
    # print("📱 SEARCH RESULTS")
    # print("="*80)
    # print(f"{'No.':<3} {'Name':<20} {'Phone':<15} {'Email':<20}")
    # print("-"*80)
    # for i, contact in enumerate(results, 1):
    #     email = contact[2] if contact[2] else ""
    #     print(f"{i:<3} {contact[0]:<20} {contact[1]:<15} {email:<20}")
        
def edit_contact():
    """Edits an existing contact."""

    if not contacts:
        print("❌ No contacts to edit.")
        return
    
    try:
        contact_id = int(input("\nEnter the ID of the contact to edit: "))
        if contact_id < 1 or contact_id > len(contacts):
            print("❌ Invalid contact ID.")
            return
    except ValueError:
        print("❌ Please enter a valid number.")
        return

    # Index is ID - 1
    idx = contact_id - 1
    contact = contacts[idx]
    
    print("Leave blank to keep current")
    contact[0] = get_updated_field("Name", contact[0])
    contact[1] = get_updated_field("Phone", contact[1])
    contact[2] = get_updated_field("Email", contact[2])
    contact[3] = get_updated_field("Address", contact[3], True)
    contact[4] = get_updated_field("Notes", contact[4], True)
    contact[5] = datetime.now().strftime("%Y-%m-%d")

    print(f"✅ Contact '{contact[0]}' updated successfully!") 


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

    print(f"🗑 Contact '{deleted_contact[0]}' deleted successfully!")

def display_menu():
    """Displays the menu options."""
    print("\n=== Contact Manager Menu ===")
    for idx, item in enumerate(menu_items, 1):
        print(f"{idx}. {item}")
        
    return input(f"Enter your choice (1-{len(menu_items)}): ").strip()


def main():
    """Main contact manager loop."""
    
    while True:
        print("\n" + "="*60)
        print("📱 Simple Command-Line Contact Manager")
        print("="*60)
     
        # display_menu()
        
        # choice = input(f"Enter your choice (1-{len(menu_items)}): ").strip()

        match display_menu():
            case '1':
                add_contact()
            case '2':
                view_contacts()
            case '3':
                search_term = input("Enter name, phone, or email to search: ").strip()
                search_contact(search_term)
            case '4':

                edit_contact()
            case '5':

                id_str = input("Enter the contact ID to delete: ").strip()
                delete_contact(id_str)
            case '6':

                print("👋 Thank you for using Phone Book CLI. Goodbye!")
                break
            case _:
                print("❌ Invalid choice. Please enter a number between 1 and 6.")
        
main()
