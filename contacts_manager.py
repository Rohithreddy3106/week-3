# Contact Management System
# Week 3 Project - Functions & Dictionaries

import json
import re
from datetime import datetime, timedelta
import csv
import os

# File to store contacts
DATA_FILE = "contacts_data.json"


def validate_phone(phone):
    """Validate phone number format - accepts 10-15 digits"""
    # Remove all non-digit characters
    digits = re.sub(r'\D', '', phone)
    
    # Check if we have 10-15 digits (international format)
    if 10 <= len(digits) <= 15:
        return True, digits
    return False, None


def validate_email(email):
    """Validate email format"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None


def load_contacts():
    """Load contacts from JSON file"""
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, 'r') as f:
                return json.load(f)
        except:
            return {}
    return {}


def save_contacts(contacts):
    """Save contacts to JSON file"""
    with open(DATA_FILE, 'w') as f:
        json.dump(contacts, f, indent=2)
    print(f"✅ Contacts saved to {DATA_FILE}")


def add_contact(contacts):
    """Add a new contact to the dictionary"""
    print("\n--- ADD NEW CONTACT ---")
    
    # Get contact name
    while True:
        name = input("Enter contact name: ").strip()
        if name:
            if name in contacts:
                print(f"Contact '{name}' already exists!")
                choice = input("Do you want to update instead? (y/n): ").lower()
                if choice == 'y':
                    update_contact(contacts, name)
                    return contacts
            break
        print("Name cannot be empty!")
    
    # Get phone number with validation
    while True:
        phone = input("Enter phone number: ").strip()
        is_valid, cleaned_phone = validate_phone(phone)
        if is_valid:
            break
        print("Invalid phone number! Please enter 10-15 digits.")
    
    # Get email with validation
    while True:
        email = input("Enter email (optional, press Enter to skip): ").strip()
        if not email or validate_email(email):
            break
        print("Invalid email format!")
    
    # Get additional info
    address = input("Enter address (optional): ").strip()
    group = input("Enter group (Friends/Work/Family/Other): ").strip() or "Other"
    
    # Store in dictionary
    contacts[name] = {
        'phone': cleaned_phone,
        'email': email if email else None,
        'address': address if address else None,
        'group': group,
        'created_at': datetime.now().isoformat(),
        'updated_at': datetime.now().isoformat()
    }
    
    print(f"✅ Contact '{name}' added successfully!")
    return contacts


def search_contacts(contacts, search_term):
    """Search contacts by name (partial match)"""
    search_term = search_term.lower()
    results = {}
    
    for name, info in contacts.items():
        if search_term in name.lower():
            results[name] = info
    
    return results


def display_search_results(results):
    """Display search results in formatted way"""
    if not results:
        print("No contacts found.")
        return
    
    print(f"\nFound {len(results)} contact(s):")
    print("-" * 50)
    
    for i, (name, info) in enumerate(results.items(), 1):
        print(f"{i}. {name}")
        print(f"   📞 Phone: {info['phone']}")
        if info['email']:
            print(f"   📧 Email: {info['email']}")
        if info['address']:
            print(f"   📍 Address: {info['address']}")
        print(f"   👥 Group: {info['group']}")
        print()


def view_all_contacts(contacts):
    """Display all contacts"""
    if not contacts:
        print("\n❌ No contacts found.\n")
        return
    
    print(f"\n--- ALL CONTACTS ({len(contacts)} total) ---")
    print("=" * 60)
    
    for name, info in contacts.items():
        print(f"👤 {name}")
        print(f"   📞 {info['phone']}")
        if info['email']:
            print(f"   📧 {info['email']}")
        if info['address']:
            print(f"   📍 {info['address']}")
        print(f"   👥 {info['group']}")
        print("-" * 40)
    print()


def update_contact(contacts, name=None):
    """Update an existing contact"""
    print("\n--- UPDATE CONTACT ---")
    
    if name is None:
        name = input("Enter contact name to update: ").strip()
    
    # Check if contact exists
    if name not in contacts:
        print(f"❌ Contact '{name}' not found.\n")
        return contacts
    
    contact = contacts[name]
    print(f"\nUpdating contact: {name}")
    
    # Update phone
    new_phone = input(f"Phone [{contact['phone']}]: ").strip()
    if new_phone:
        is_valid, cleaned_phone = validate_phone(new_phone)
        if is_valid:
            contact['phone'] = cleaned_phone
        else:
            print("Invalid phone number!")
            return contacts
    
    # Update email
    new_email = input(f"Email [{contact['email'] or ''}]: ").strip()
    if new_email:
        if validate_email(new_email):
            contact['email'] = new_email
        else:
            print("Invalid email!")
            return contacts
    elif new_email == "":
        contact['email'] = None
    
    # Update address
    new_address = input(f"Address [{contact['address'] or ''}]: ").strip()
    if new_address:
        contact['address'] = new_address
    
    # Update group
    new_group = input(f"Group [{contact['group']}]: ").strip()
    if new_group:
        contact['group'] = new_group
    
    contact['updated_at'] = datetime.now().isoformat()
    print(f"✅ Contact '{name}' updated successfully!\n")
    
    return contacts


def delete_contact(contacts):
    """Delete a contact"""
    print("\n--- DELETE CONTACT ---")
    
    name = input("Enter contact name to delete: ").strip()
    
    if name in contacts:
        confirmation = input(f"Are you sure you want to delete '{name}'? (y/n): ").lower()
        if confirmation == 'y':
            del contacts[name]
            print(f"✅ Contact '{name}' deleted successfully!\n")
    else:
        print(f"❌ Contact '{name}' not found.\n")
    
    return contacts


def export_to_csv(contacts):
    """Export contacts to CSV file"""
    if not contacts:
        print("\n❌ No contacts to export.\n")
        return
    
    csv_file = "contacts_export.csv"
    try:
        with open(csv_file, 'w', newline='', encoding='utf-8') as f:
            fieldnames = ['Name', 'Phone', 'Email', 'Address', 'Group', 'Created', 'Updated']
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            
            writer.writeheader()
            for name, info in contacts.items():
                writer.writerow({
                    'Name': name,
                    'Phone': info['phone'],
                    'Email': info['email'] or '',
                    'Address': info['address'] or '',
                    'Group': info['group'],
                    'Created': info['created_at'],
                    'Updated': info['updated_at']
                })
        
        print(f"\n✅ Contacts exported to {csv_file}\n")
    except Exception as e:
        print(f"\n❌ Error exporting contacts: {e}\n")


def show_statistics(contacts):
    """Display contact statistics"""
    if not contacts:
        print("\n❌ No contacts to display statistics.\n")
        return
    
    print("\n--- CONTACT STATISTICS ---")
    print(f"Total Contacts: {len(contacts)}\n")
    
    # Count by group
    groups = {}
    for info in contacts.values():
        group = info['group']
        groups[group] = groups.get(group, 0) + 1
    
    print("Contacts by Group:")
    for group in sorted(groups.keys()):
        print(f"  {group}: {groups[group]} contact(s)")
    
    # Recently updated (last 7 days)
    today = datetime.now()
    week_ago = today - timedelta(days=7)
    
    recent_count = 0
    for info in contacts.values():
        updated = datetime.fromisoformat(info['updated_at'])
        if updated >= week_ago:
            recent_count += 1
    
    print(f"\nRecently Updated (last 7 days): {recent_count}\n")


def main():
    """Main menu loop"""
    contacts = load_contacts()
    
    if not os.path.exists(DATA_FILE):
        print("✅ No existing contacts file found. Starting fresh.\n")
    
    while True:
        print("=" * 30)
        print("      MAIN MENU")
        print("=" * 30)
        print("1. Add New Contact")
        print("2. Search Contact")
        print("3. Update Contact")
        print("4. Delete Contact")
        print("5. View All Contacts")
        print("6. Export to CSV")
        print("7. View Statistics")
        print("8. Exit")
        print("=" * 30)
        
        choice = input("Enter your choice (1-8): ").strip()
        
        if choice == '1':
            contacts = add_contact(contacts)
            save_contacts(contacts)
        elif choice == '2':
            search_term = input("\nEnter name to search: ").strip()
            results = search_contacts(contacts, search_term)
            display_search_results(results)
        elif choice == '3':
            contacts = update_contact(contacts)
            save_contacts(contacts)
        elif choice == '4':
            contacts = delete_contact(contacts)
            save_contacts(contacts)
        elif choice == '5':
            view_all_contacts(contacts)
        elif choice == '6':
            export_to_csv(contacts)
        elif choice == '7':
            show_statistics(contacts)
        elif choice == '8':
            save_contacts(contacts)
            print("\n" + "=" * 50)
            print("Thank you for using Contact Management System!")
            print("=" * 50 + "\n")
            break
        else:
            print("❌ Invalid choice. Please try again.\n")


if __name__ == "__main__":
    main()
