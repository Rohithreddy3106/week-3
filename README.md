# Contact Management System

## Project Description

The Contact Management System is a Python-based application that allows users to store, search, update, and manage contact information efficiently. Built as a Week 3 project focusing on functions and dictionaries in Python.

## Features

- ✅ **Add New Contact** - Create new contacts with validation
- ✅ **Search Contact** - Find contacts by name (partial match)
- ✅ **Update Contact** - Modify existing contact details
- ✅ **Delete Contact** - Remove contacts with confirmation
- ✅ **View All Contacts** - Display all stored contacts
- ✅ **Export to CSV** - Export contacts to CSV format
- ✅ **View Statistics** - See contact statistics and grouping
- ✅ **Phone Number Validation** - Supports 10-15 digit formats
- ✅ **Email Validation** - Validates email format
- ✅ **JSON Persistence** - Automatically saves/loads data

## Technologies Used

- **Python 3.x** - Core language
- **JSON** - Data persistence
- **CSV** - Data export
- **Regular Expressions** - Input validation
- **datetime** - Timestamp tracking

## Project Structure

```
week3-contact-manager/
├── contacts_manager.py      # Main application
├── test_contacts.py         # Unit tests
├── contacts_data.json       # Contact storage (auto-generated)
├── contacts_export.csv      # Export file (auto-generated)
├── README.md               # Project documentation
├── requirements.txt        # Dependencies
└── .gitignore             # Git ignore rules
```

## How to Run

### Prerequisites
- Python 3.6 or higher
- No external dependencies required (uses only standard library)

### Installation & Execution

1. **Clone or download the repository**
   ```bash
   git clone <repository-url>
   cd week3-contact-manager
   ```

2. **Run the application**
   ```bash
   python contacts_manager.py
   ```

3. **Run tests**
   ```bash
   python test_contacts.py
   ```

## Usage

When you run the application, you'll see an interactive menu:

```
==============================
      MAIN MENU
==============================
1. Add New Contact
2. Search Contact
3. Update Contact
4. Delete Contact
5. View All Contacts
6. Export to CSV
7. View Statistics
8. Exit
==============================
```

### Example Workflow

1. **Add a contact**: Select option 1, enter details, and confirm
2. **View all**: Select option 5 to see all stored contacts
3. **Search**: Select option 2 and enter partial name
4. **Update**: Select option 3 to modify contact details
5. **Statistics**: Select option 7 to see contact grouping
6. **Export**: Select option 6 to save contacts as CSV

## Validation Rules

### Phone Number
- Accepts 10-15 digits
- Supports international formats (e.g., +1, +91)
- Strips all non-digit characters

### Email
- Standard email format validation
- Pattern: `user@domain.extension`
- Optional field (can be skipped)

## Data Storage

- Contacts are stored in `contacts_data.json` (auto-created)
- Data persists between sessions
- Timestamps track creation and last update dates

## Testing

Run the comprehensive test suite:
```bash
python test_contacts.py
```

Tests include:
- ✅ Phone validation (valid/invalid formats)
- ✅ Email validation (correct format checking)
- ✅ Contact search functionality
- ✅ File save/load operations

## Learning Objectives (Week 3)

This project demonstrates:
- Working with **functions** and **dictionaries**
- Input validation using **regular expressions**
- File I/O with **JSON**
- Data export with **CSV**
- Menu-driven application design
- Error handling and user feedback

## Author

Created as part of Week 3 Python programming coursework.

## License

Educational project - Free to use and modify.
