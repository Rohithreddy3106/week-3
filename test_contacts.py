"""
Unit tests for Contact Management System
Tests validation functions and core functionality
"""
from contacts_manager import (
    validate_phone, validate_email, search_contacts,
    load_contacts, save_contacts
)
import os


def test_validate_phone():
    """Test phone number validation"""
    # Valid phone numbers
    assert validate_phone("9876543210")[0] == True
    assert validate_phone("+91 9876543210")[0] == True
    assert validate_phone("+1 (234) 567-8900")[0] == True
    assert validate_phone("123-456-7890")[0] == True
    
    # Invalid phone numbers
    assert validate_phone("123")[0] == False
    assert validate_phone("abc")[0] == False
    
    print("✅ Phone validation tests passed!")


def test_validate_email():
    """Test email validation"""
    # Valid emails
    assert validate_email("test@gmail.com") == True
    assert validate_email("user.name@example.co.uk") == True
    assert validate_email("john+doe@company.org") == True
    
    # Invalid emails
    assert validate_email("invalid-email") == False
    assert validate_email("@example.com") == False
    assert validate_email("user@") == False
    
    print("✅ Email validation tests passed!")


def test_search_contacts():
    """Test contact search functionality"""
    contacts = {
        "John Doe": {
            "phone": "1234567890",
            "email": "john@example.com",
            "address": "123 Main St",
            "group": "Friends",
            "created_at": "2024-01-15T10:00:00",
            "updated_at": "2024-01-15T10:00:00"
        },
        "Jane Smith": {
            "phone": "9876543210",
            "email": "jane@example.com",
            "address": "456 Oak Ave",
            "group": "Work",
            "created_at": "2024-01-16T10:00:00",
            "updated_at": "2024-01-16T10:00:00"
        }
    }
    
    # Search for John
    results = search_contacts(contacts, "john")
    assert len(results) == 1
    assert "John Doe" in results
    
    # Search for partial match
    results = search_contacts(contacts, "Smith")
    assert len(results) == 1
    assert "Jane Smith" in results
    
    # Search with no results
    results = search_contacts(contacts, "xyz")
    assert len(results) == 0
    
    print("✅ Search functionality tests passed!")


def test_file_operations():
    """Test save and load functionality"""
    # Clean up test file
    if os.path.exists("test_contacts_data.json"):
        os.remove("test_contacts_data.json")
    
    # Rename DATA_FILE temporarily for testing
    import contacts_manager
    original_file = contacts_manager.DATA_FILE
    contacts_manager.DATA_FILE = "test_contacts_data.json"
    
    test_contacts = {
        "Alice": {
            "phone": "5551234567",
            "email": "alice@example.com",
            "address": "789 Pine Rd",
            "group": "Family",
            "created_at": "2024-01-01T10:00:00",
            "updated_at": "2024-01-01T10:00:00"
        }
    }
    
    # Save and load
    save_contacts(test_contacts)
    loaded = load_contacts()
    
    assert len(loaded) == 1
    assert "Alice" in loaded
    assert loaded["Alice"]["email"] == "alice@example.com"
    
    # Clean up
    if os.path.exists("test_contacts_data.json"):
        os.remove("test_contacts_data.json")
    
    # Restore original
    contacts_manager.DATA_FILE = original_file
    
    print("✅ File operations tests passed!")


def run_all_tests():
    """Run all tests"""
    print("=" * 50)
    print("Running Contact Management System Tests")
    print("=" * 50)
    print()
    
    test_validate_phone()
    test_validate_email()
    test_search_contacts()
    test_file_operations()
    
    print()
    print("=" * 50)
    print("✅ All tests passed successfully!")
    print("=" * 50)


if __name__ == "__main__":
    run_all_tests()