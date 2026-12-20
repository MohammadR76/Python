# Python Address Book

![Python 3.6+](https://img.shields.io/badge/Python-3.6%2B-3776AB?logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/dependencies-standard%20library%20only-2E7D32)

A terminal app for adding, viewing, updating, and deleting contacts. Each contact stores a name, phone number, email address, and street address. Changes are saved locally in CSV format and loaded the next time you run the app.

## Quick start

With Python 3.6 or later installed, open a terminal in the project folder and run:

```bash
python3 Project_Python.py
```

On Windows, you can use `py Project_Python.py`. No packages or database setup are required.

On the first run, `This file does not exist` means there is no saved address book yet. Choose **1** to add your first contact. The app creates `address_book.txt` when it saves that contact.

## Menu

| Choice | Action | How it works |
| --- | --- | --- |
| `1` | Add | Enter a name, phone number, email, and address. Use digits only for the phone number. |
| `2` | View | Display all contacts and their details. |
| `3` | Update | Find a contact by phone number and change the name, email, or address. |
| `4` | Delete | Enter a phone number to remove the first matching contact immediately. |
| `5` | Exit | Close the app. Changes are already saved. |

## Example session

Choose `1` to add a contact, then `2` to verify the saved details. The repeated menu is omitted below.

```text
Enter your choice (1/2/3/4/5): 1
Add new contacts:
Name: Alex Morgan
Phone: 2025550142
Email: alex@example.com
Address:42 Maple Street
Alex Morgan has been added to your address book

Enter your choice (1/2/3/4/5): 2
Your Address Book:
Name : Alex Morgan
Phone : 2025550142
Email : alex@example.com
Address : 42 Maple Street
------------------------------
```

## Editing contacts

- **Change one field at a time.** Press Enter to skip fields you want to keep. If you fill in multiple fields, only the first non-empty answer is applied, in this order: name, email, address.
- Phone numbers cannot be edited. To change one, delete the old entry and add a new one.
- Duplicate phone numbers are allowed. Updates and deletions affect only the first match.

## Files and privacy

- `Project_Python.py` — the address book application.
- `arg.py` — a separate example that prints `sys.argv`. Run `python3 arg.py hello world` to see how Python receives command-line arguments. The address book does not use this script.
- `address_book.txt` — a generated CSV file with the header `Name,Phone,Email,Address`. The app reads and writes this file in the current working directory, so launch it from the same folder each time.

**Keep personal data out of GitHub.** Contacts are stored in plain text. Add this line to `.gitignore` before committing your files:

```gitignore
address_book.txt
```
