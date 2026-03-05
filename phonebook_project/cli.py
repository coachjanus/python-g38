from db import load_contacts
from app import add_contact, view_contacts, search_contact, edit_contact, delete_contact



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
    
    print("\n" + "="*60)
    print("📱 Simple Command-Line Contact Manager")
    print("="*60)
    
    for idx, item in enumerate(menu_items, 1):
        print(f"{idx}. {item}")
        
    return input(f"Enter your choice (1-{len(menu_items)}): ").strip()


def cli(db_name):
    contacts = load_contacts(db_name)
    while True:
        match display_menu():
            case "1":
                add_contact(contacts, db_name)
            case "2":
                view_contacts(contacts)
            case "3":
                search_contact(contacts)
            case "4":
                edit_contact(contacts, db_name)
            case "5":
                delete_contact(contacts, db_name)
            case '6':
                print("👋 Thank you for using Phone Book CLI. Goodbye!")
                break
            case _:
                print("❌ Invalid choice. Please enter a number between 1 and 6.")
