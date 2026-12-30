# =====================================================================
# START: menu.py (Owner: Abdulrahman - CLI Imports & Menu Helpers)
# Imports shared functions and provides the numbered console menu.
# =====================================================================

from library_system import (
    add_book,
    check_availability,
    delete_book,
    edit_book,
    filter_books,
    find_book_index,
    format_book,
    format_status,
    load_books,
    search_books,
)


def print_menu():
    # Print the numbered CLI options for the user.
    print("\n--- Library Menu ---")
    print("1. Add book")
    print("2. List books")
    print("3. Edit book")
    print("4. Delete book")
    print("5. Search books")
    print("6. Filter books")
    print("7. Check availability")
    print("0. Exit")

# =====================================================================
# END: menu.py (Owner: Abdulrahman)
# =====================================================================


# =====================================================================
# START: display.py (Owner: Osama - Console List Display Helper)
# Prints books as a numbered list in the terminal.
# =====================================================================

def show_books(items):
    # Show a message if no books match, otherwise print numbered lines.
    if len(items) == 0:
        print("No books found.")
        return
    num = 1
    for book in items:
        print(str(num) + ". " + format_book(book))
        num = num + 1

# =====================================================================
# END: display.py (Owner: Osama)
# =====================================================================


# =====================================================================
# START: validation.py (Owner: Foad - Interactive Input Prompts)
# Repeats prompts until the user enters valid, non-empty data.
# =====================================================================

def prompt_non_empty(label):
    # Keep asking until the input is not blank.
    while True:
        value = input(label).strip()
        if value != "":
            return value
        print("This field cannot be empty. Please try again.")


def prompt_availability(label):
    # Keep asking until the status is Available or Unavailable.
    while True:
        value = input(label).strip()
        lowered = value.lower()
        if lowered == "available" or lowered == "unavailable":
            return format_status(value)
        print("Availability must be Available or Unavailable.")


def prompt_unique_code(books, label, ignore_code=""):
    # Keep asking until the code is not used by another book.
    ignored = str(ignore_code).strip().lower()
    while True:
        code = prompt_non_empty(label)
        if ignored != "" and code.lower() == ignored:
            return code
        if find_book_index(books, code) == -1:
            return code
        print("Book code already exists. Please try again.")

# =====================================================================
# END: validation.py (Owner: Foad)
# =====================================================================


# =====================================================================
# START: main.py (Owner: Wahba - Main Controller & Entry Point)
# Runs the main CLI loop and connects user choices to features.
# =====================================================================

def main():
    # Load saved books from JSON once at startup.
    books = load_books()

    while True:
        print_menu()
        choice = input("Choice: ").strip()

        if choice == "1":
            # Add a new book after validating each field.
            title = prompt_non_empty("Title: ")
            author = prompt_non_empty("Author: ")
            category = prompt_non_empty("Category: ")
            code = prompt_unique_code(books, "Code: ")
            availability = prompt_availability("Availability (Available/Unavailable): ")
            ok, msg = add_book(books, title, author, category, code, availability)
            print(msg)

        elif choice == "2":
            # Display all loaded books.
            show_books(books)

        elif choice == "3":
            # Edit an existing book by its current code.
            old_code = input("Code of book to edit: ").strip()
            if find_book_index(books, old_code) == -1:
                print("Book not found.")
                continue
            title = prompt_non_empty("New title: ")
            author = prompt_non_empty("New author: ")
            category = prompt_non_empty("New category: ")
            new_code = prompt_unique_code(books, "New code: ", ignore_code=old_code)
            availability = prompt_availability("New availability (Available/Unavailable): ")
            ok, msg = edit_book(books, old_code, title, author, category, new_code, availability)
            print(msg)

        elif choice == "4":
            # Delete a book by code.
            code = input("Code of book to delete: ").strip()
            ok, msg = delete_book(books, code)
            print(msg)

        elif choice == "5":
            # Search books by keyword.
            keyword = input("Keyword: ")
            show_books(search_books(books, keyword))

        elif choice == "6":
            # Filter books by category and availability.
            category = input("Category (blank for all): ")
            availability = input("Availability (Available/Unavailable, blank for all): ")
            show_books(filter_books(books, category, availability, ""))

        elif choice == "7":
            # Check availability status for a single book code.
            code = input("Code: ").strip()
            ok, msg = check_availability(books, code)
            print(msg)

        elif choice == "0":
            # Exit the program loop.
            print("Goodbye.")
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()

# =====================================================================
# END: main.py (Owner: Wahba)
# =====================================================================