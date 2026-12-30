import json
import os
import sys

# =====================================================================
# START: storage.py (Owner: Moaz - Data Persistence & JSON Manager)
# Loads books.json on startup and saves changes safely.
# =====================================================================

def get_data_path():
    # Use the EXE folder when frozen, or the script folder during development.
    if getattr(sys, "frozen", False):
        folder = os.path.dirname(os.path.abspath(sys.executable))
    else:
        folder = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(folder, "books.json")


def load_books():
    # Read books from JSON; create an empty file if it does not exist.
    path = get_data_path()
    if not os.path.exists(path):
        save_books([])
        return []
    try:
        # utf-8-sig supports both normal UTF-8 and UTF-8 with BOM.
        with open(path, "r", encoding="utf-8-sig") as f:
            data = json.load(f)
    except (OSError, json.JSONDecodeError):
        return []
    if not isinstance(data, list):
        return []
    return data


def save_books(books):
    # Write the full book list back to books.json with readable formatting.
    path = get_data_path()
    with open(path, "w", encoding="utf-8") as f:
        json.dump(books, f, indent=4, ensure_ascii=False)

# =====================================================================
# END: storage.py (Owner: Moaz)
# =====================================================================


# =====================================================================
# START: validation.py (Owner: Foad - Input Validation & Error Handling)
# Checks codes, required text fields, and availability status.
# =====================================================================

def find_book_index(books, code):
    # Find a book index by code (case-insensitive); return -1 if missing.
    target = str(code).strip().lower()
    if target == "":
        return -1
    i = 0
    while i < len(books):
        current = str(books[i].get("code", "")).strip().lower()
        if current == target:
            return i
        i = i + 1
    return -1


def check_fields(title, author, category, code, availability):
    # Make sure no required field is empty and status is valid.
    if str(title).strip() == "":
        return False, "Title cannot be empty."
    if str(author).strip() == "":
        return False, "Author cannot be empty."
    if str(category).strip() == "":
        return False, "Category cannot be empty."
    if str(code).strip() == "":
        return False, "Code cannot be empty."
    status = str(availability).strip().lower()
    if status != "available" and status != "unavailable":
        return False, "Availability must be Available or Unavailable."
    return True, ""


def format_status(availability):
    # Normalize availability text to "Available" or "Unavailable".
    if str(availability).strip().lower() == "available":
        return "Available"
    return "Unavailable"

# =====================================================================
# END: validation.py (Owner: Foad)
# =====================================================================


# =====================================================================
# START: entry.py (Owner: Amgad - Data Entry & Updates)
# Adds new books and updates existing book records.
# =====================================================================

def add_book(books, title, author, category, code, availability):
    # Validate inputs, block duplicate codes, then append and save.
    valid, msg = check_fields(title, author, category, code, availability)
    if not valid:
        return False, msg

    clean_code = str(code).strip()
    if find_book_index(books, clean_code) != -1:
        return False, "Book code already exists."

    book = {
        "title": str(title).strip(),
        "author": str(author).strip(),
        "category": str(category).strip(),
        "code": clean_code,
        "availability": format_status(availability),
    }
    books.append(book)
    save_books(books)
    return True, "Book added."


def edit_book(books, old_code, title, author, category, new_code, availability):
    # Find the target book, validate new values, update it, and save.
    index = find_book_index(books, old_code)
    if index == -1:
        return False, "Book not found."

    valid, msg = check_fields(title, author, category, new_code, availability)
    if not valid:
        return False, msg

    clean_new_code = str(new_code).strip()
    if clean_new_code.lower() != str(old_code).strip().lower():
        if find_book_index(books, clean_new_code) != -1:
            return False, "Another book already uses this code."

    books[index]["title"] = str(title).strip()
    books[index]["author"] = str(author).strip()
    books[index]["category"] = str(category).strip()
    books[index]["code"] = clean_new_code
    books[index]["availability"] = format_status(availability)
    save_books(books)
    return True, "Book updated."

# =====================================================================
# END: entry.py (Owner: Amgad)
# =====================================================================


# =====================================================================
# START: display.py (Owner: Osama - Removal & Display)
# Removes books by code and formats book lines for output.
# =====================================================================

def delete_book(books, code):
    # Remove a book by its code and save the updated list.
    index = find_book_index(books, code)
    if index == -1:
        return False, "Book not found."
    books.pop(index)
    save_books(books)
    return True, "Book deleted."


def format_book(book):
    # Format one book dictionary as a single readable text line.
    return (
        "[" + str(book.get("code", "")) + "] "
        + str(book.get("title", ""))
        + " | " + str(book.get("author", ""))
        + " | " + str(book.get("category", ""))
        + " | " + str(book.get("availability", ""))
    )

# =====================================================================
# END: display.py (Owner: Osama)
# =====================================================================


# =====================================================================
# START: search.py (Owner: Yassen - Search & Filter)
# Searches books by keyword, filters them, and checks availability.
# =====================================================================

def search_books(books, keyword):
    # Search across title, author, category, and code.
    word = str(keyword).strip().lower()
    if word == "":
        return books
    results = []
    for book in books:
        if (
            word in str(book.get("title", "")).lower()
            or word in str(book.get("author", "")).lower()
            or word in str(book.get("category", "")).lower()
            or word in str(book.get("code", "")).lower()
        ):
            results.append(book)
    return results


def filter_books(books, category="", availability="", keyword=""):
    # Filter books by keyword first, then by category and availability.
    cat = str(category).strip().lower()
    avail = str(availability).strip().lower()
    results = []
    for book in search_books(books, keyword):
        book_cat = str(book.get("category", "")).strip().lower()
        book_avail = str(book.get("availability", "")).strip().lower()
        if cat != "" and cat != "all" and book_cat != cat:
            continue
        if avail != "" and avail != "all" and book_avail != avail:
            continue
        results.append(book)
    return results


def check_availability(books, code):
    # Check if a book exists and return its availability status.
    if str(code).strip() == "":
        return False, "Enter a book code."
    index = find_book_index(books, code)
    if index == -1:
        return False, "Book not found."
    status = str(books[index].get("availability", ""))
    return True, "Status: " + status

# =====================================================================
# END: search.py (Owner: Yassen)
# =====================================================================