# 📒 Contact Book (Python CLI App)

A simple **command-line contact book** built with core Python only. You can add, view, search, edit, and delete contacts, and everything is **saved to a file**, so your contacts are still there the next time you open the app.

This is a beginner project made to practice Python fundamentals and to learn how to find and fix bugs in real code.

---

## ✨ Features

- ➕ **Add contact** with name, phone, and optional email
- 📋 **View all contacts** in a neat table, sorted A to Z
- 🔍 **Search** by name or phone number (partial match, capital letters ignored)
- ✏️ **Edit contact** (press Enter to keep the old value)
- 🗑️ **Delete contact** with a "Are you sure?" confirmation
- 💾 **Auto-save** to a `contacts.json` file after every change
- ✅ **Input validation** for names, phone numbers, and emails
- 🛡️ **Safe error handling**: the app does not crash on wrong input or a damaged data file

---

## 🧠 Python Topics Used in This Project

| Topic | Where it is used |
|---|---|
| **Variables and data types** (`str`, `int`, `bool`, `dict`, `list`, `tuple`) | Throughout the project |
| **Dictionaries** (nested) | Contacts are stored as `{name: {"phone": ..., "email": ...}}` |
| **Lists** | Collecting search matches |
| **Functions** (parameters, `return`, docstrings) | Every feature is its own function |
| **Avoiding global variables** | `contacts` is passed into functions as a parameter |
| **Loops** (`while True`, `for`, `enumerate`) | Menu loop, listing contacts |
| **Conditions** (`if / elif / else`) | Menu choices, validation |
| **String methods** (`strip`, `split`, `join`, `lower`, `replace`, `isdigit`, `startswith`, `count`) | Cleaning and validating input |
| **f-strings and formatting** (`:<22`) | Printing the contact table |
| **Sorting** (`sorted`, `key=str.lower`) | Showing contacts in A-Z order |
| **File handling** (`with open(...)`) | Reading and writing `contacts.json` |
| **JSON** (`json.load`, `json.dump`) | Saving and loading contact data |
| **Exception handling** (`try / except`) | Missing file, damaged file, `Ctrl+C` |
| **Modules** (`json`, `os`) | File saving and backup |
| **Input validation** | 10-digit phone check, simple email check |
| **Reusable helper functions** | `clean_phone`, `is_valid_email`, `ask_yes_no`, `find_name` |
| **Constants** (`FILE_NAME`) | File names written in one place |
| **`if __name__ == "__main__"`** | Runs the app only when the file is executed directly |
| **Code comments and docstrings** | Explain what each part does |

---

## 📁 Project Structure

```
contact-book/
├── contact_book.py     # The main program
├── README.md           # This file
├── .gitignore          # Tells Git to ignore personal data files
└── contacts.json       # Created automatically when you add your first contact
```

---

## ⚙️ Requirements

- **Python 3.8 or newer**
- No extra libraries needed (only built-in modules)

Check your Python version:

```bash
python --version
```

---

## ▶️ How to Run

```bash
# 1. Clone the repository
git clone https://github.com/<your-username>/contact-book.git

# 2. Go into the folder
cd contact-book

# 3. Run the app
python contact_book.py
```

> On some systems, use `python3` instead of `python`.

---

## 🖥️ Example

```
Welcome to Contact Book! 0 contact(s) loaded.

-------------------------------------------------------
--- Contact Book Menu ---
1. Add contact
2. View all contacts
3. Search contact
4. Edit contact
5. Delete contact
6. Exit
Enter your choice (1 to 6): 1
*******************************************************
Enter contact's name: Anu
Enter phone number (10 digits): 9123456780
Enter email (optional):
Contact Anu has been added successfully!

Enter your choice (1 to 6): 2
*******************************************************
--- Contact List (2 total) ---
No.  Name                  Phone         Email
-------------------------------------------------------
1    Anu                   9123456780    -
2    Raj Kumar             9876543210    raj@gmail.com
```

---

## 📏 Validation Rules

| Field | Rule |
|---|---|
| Name | Cannot be empty. Extra spaces are removed. Duplicate names (any capitalization) are not allowed. |
| Phone | Must be exactly **10 digits**. Spaces, dashes, and a leading `+91` are accepted and cleaned automatically. |
| Email | Optional. If given, it must look like `name@domain.com`. |

---

## 💾 How Data Is Stored

Contacts are saved in a readable JSON file named `contacts.json`:

```json
{
    "Raj Kumar": {
        "phone": "9876543210",
        "email": "raj@gmail.com"
    }
}
```

If `contacts.json` ever gets damaged, the app saves a copy as `contacts_damaged_backup.json` and starts with an empty contact book, so no data is silently lost.

---

## 🐞 What I Learned (Bugs Fixed from Version 1)

Version 1 had several bugs. Finding and fixing them taught me a lot:

| Bug in Version 1 | Lesson learned |
|---|---|
| `int(input()).strip()` crashed the program | `int` has no `.strip()`. Clean the text first, convert after. |
| Compared a number with text (`1 == "1"` is `False`) | Know your data types. |
| `if phone is not True:` blocked every contact | `is` checks identity, not content. Use `isdigit()`. |
| Delete printed "deleted" but never deleted | Always test that the action really happened (`del`). |
| Saved data before validating it | **Validate first, save after.** |
| `raise KeyError(...)` ran after every view | Use `raise` only for real problems. |
| Typo `details['emial']` caused `KeyError` | Spelling in dictionary keys matters. |
| Data was lost when the program closed | Save to a file (JSON). |

---

## 🚀 Future Improvements

- [ ] Rewrite using **OOP** (a `Contact` class and a `ContactBook` class)
- [ ] Export contacts to **CSV / Excel**
- [ ] Store contacts in a **SQLite** database
- [ ] Add **unit tests** with `pytest`
- [ ] Add groups (Family, Friends, Work) and birthdays
- [ ] Build a simple GUI with **Tkinter** or a web app with **Streamlit**

---

## 👨‍💻 Author

**Santhosh KM**
BCA Student | Aspiring Data Scientist and ML Engineer

⭐ If this project helped you, feel free to star the repository!

---

## 📄 License

This project is free to use for learning purposes.
