# Contact Book

A simple console program to manage contacts: add, display, search, and delete.

## How to run

```
python contact_book.py
```

## Features

- Numbered menu: add, display, search, delete, and exit.
- Search works by name or phone number, and a part of the name or number is enough. Upper and lower case do not matter.
- Delete needs the full name (any case) or the full phone number, so you don't delete the wrong contact by mistake.
- Tells you when a contact is not found.
- Contacts are saved in a `contacts.json` file, so they are still there after you close the program.
- Handles invalid menu input (letters or numbers outside the menu).
