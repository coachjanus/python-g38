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
    prompt = f"{field} [{current}]: "
    value = input(prompt).strip()
    if not value:
        return current
    normalized = normalize(value)
    return normalized if normalized else None if optional else normalized

def data_table(contacts_dict, title):
    print("\n" + "="*80)
    print(f"📱 {title.upper()}")
    print("="*80)
    print(f"{'No.':<3} {'Name':<20} {'Phone':<15} {'Email':<20} {'Added':<10}")
    print("-"*80)
    
    for i, contact in enumerate(contacts_dict.values(), 1):
        print(f"{i:<3} {contact['name']:<20} {contact['phone']:<15} "
              f"{contact['email']:<20} {contact['added'][:10]:<10}")

def main():
    test_str = "  John Doe  "
    print(f"Original: '{test_str}' | Normalized: '{normalize(test_str)}'")
    
    print(dir(normalize))
    
    import builtins
    print(dir(builtins))

if __name__ == "__main__":
    main()
