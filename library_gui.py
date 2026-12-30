# =====================================================================
# START: GUI Setup, State & Helpers (Owner: Moaz)
# Imports libraries, sets theme colors, holds shared state,
# and defines helper functions to refresh the table and clear inputs.
# =====================================================================

import tkinter as tk
from tkinter import messagebox
from tkinter import ttk

from library_system import (
    add_book,
    check_availability,
    delete_book,
    edit_book,
    filter_books,
    load_books,
)

# Theme color constants
BG_MAIN = "#EEF2F6"
BG_CARD = "#FFFFFF"
TEXT_DARK = "#1E293B"
TEXT_MUTED = "#64748B"
ACCENT = "#1D4ED8"
ACCENT_SOFT = "#DBEAFE"

# Shared state lists and selected book code
books = []
shown_books = []
selected_code = ""


def refresh_list():
    # Filter books and reload all rows into the Treeview table.
    global shown_books
    shown_books = filter_books(
        books,
        filter_category.get(),
        filter_availability.get(),
        filter_keyword.get(),
    )
    for row in book_table.get_children():
        book_table.delete(row)

    idx = 0
    for book in shown_books:
        tag = "even" if idx % 2 == 0 else "odd"
        book_table.insert(
            "",
            tk.END,
            iid=str(idx),
            values=(
                str(book.get("code", "")),
                str(book.get("title", "")),
                str(book.get("author", "")),
                str(book.get("category", "")),
                str(book.get("availability", "")),
            ),
            tags=(tag,),
        )
        idx = idx + 1


def clear_inputs():
    # Clear all entry fields and reset the selection.
    global selected_code
    selected_code = ""
    title_entry.delete(0, tk.END)
    author_entry.delete(0, tk.END)
    category_entry.delete(0, tk.END)
    code_entry.delete(0, tk.END)
    availability_box.set("Available")
    book_table.selection_remove(book_table.selection())

# =====================================================================
# END: GUI Setup, State & Helpers (Owner: Moaz)
# =====================================================================


# =====================================================================
# START: Event Handlers (Owner: Amgad)
# Handles table row selection and all action button clicks.
# =====================================================================

def on_select(event):
    # Fill form inputs with the selected book's details.
    global selected_code
    sel = book_table.selection()
    if len(sel) == 0:
        return
    index = int(sel[0])
    if index < 0 or index >= len(shown_books):
        return
    book = shown_books[index]
    selected_code = str(book.get("code", ""))
    title_entry.delete(0, tk.END)
    title_entry.insert(0, str(book.get("title", "")))
    author_entry.delete(0, tk.END)
    author_entry.insert(0, str(book.get("author", "")))
    category_entry.delete(0, tk.END)
    category_entry.insert(0, str(book.get("category", "")))
    code_entry.delete(0, tk.END)
    code_entry.insert(0, selected_code)
    availability_box.set(str(book.get("availability", "Available")))


def on_add():
    # Add a new book using values from the form fields.
    ok, msg = add_book(
        books,
        title_entry.get(),
        author_entry.get(),
        category_entry.get(),
        code_entry.get(),
        availability_box.get(),
    )
    if ok:
        clear_inputs()
        refresh_list()
        messagebox.showinfo("Done", msg)
    else:
        messagebox.showerror("Error", msg)


def on_edit():
    # Update the selected book (or the book matching the entered code).
    target = selected_code
    if target == "":
        target = code_entry.get()
    ok, msg = edit_book(
        books,
        target,
        title_entry.get(),
        author_entry.get(),
        category_entry.get(),
        code_entry.get(),
        availability_box.get(),
    )
    if ok:
        clear_inputs()
        refresh_list()
        messagebox.showinfo("Done", msg)
    else:
        messagebox.showerror("Error", msg)


def on_delete():
    # Delete the selected book (or the book matching the entered code).
    target = selected_code
    if target == "":
        target = code_entry.get()
    ok, msg = delete_book(books, target)
    if ok:
        clear_inputs()
        refresh_list()
        messagebox.showinfo("Done", msg)
    else:
        messagebox.showerror("Error", msg)


def on_check():
    # Check and display the availability status for a book code.
    target = code_entry.get().strip()
    if target == "":
        target = selected_code
    ok, msg = check_availability(books, target)
    if ok:
        messagebox.showinfo("Availability", msg)
    else:
        messagebox.showerror("Error", msg)


def on_filter():
    # Re-apply search and filter values to the table.
    refresh_list()

# =====================================================================
# END: Event Handlers (Owner: Amgad)
# =====================================================================


# =====================================================================
# START: Window Setup & Styling (Owner: Moaz)
# Creates the main window and configures ttk styles.
# =====================================================================

root = tk.Tk()
root.title("Library Book Management System")
root.geometry("920x600")
root.minsize(780, 500)
root.configure(bg=BG_MAIN)

style = ttk.Style()
style.theme_use("clam")

style.configure("Card.TFrame", background=BG_CARD)
style.configure("TLabel", background=BG_CARD, foreground=TEXT_DARK, font=("Segoe UI", 9))
style.configure("Muted.TLabel", background=BG_MAIN, foreground=TEXT_MUTED, font=("Segoe UI", 9))
style.configure("Title.TLabel", background=BG_MAIN, foreground=TEXT_DARK, font=("Segoe UI", 17, "bold"))
style.configure("TEntry", padding=6, fieldbackground="#F8FAFC", foreground=TEXT_DARK)
style.configure("TCombobox", padding=5, fieldbackground="#F8FAFC", foreground=TEXT_DARK)

style.configure("Primary.TButton", background=ACCENT, foreground="#FFFFFF", font=("Segoe UI", 9, "bold"), padding=(12, 7))
style.map("Primary.TButton", background=[("active", "#1E40AF")])

style.configure("Action.TButton", background="#FFFFFF", foreground=TEXT_DARK, font=("Segoe UI", 9), padding=(10, 7))
style.map("Action.TButton", background=[("active", "#F1F5F9")])

style.configure(
    "Treeview",
    background=BG_CARD,
    foreground=TEXT_DARK,
    fieldbackground=BG_CARD,
    rowheight=30,
    font=("Segoe UI", 9),
    borderwidth=0,
)
style.configure("Treeview.Heading", background="#F8FAFC", foreground=TEXT_MUTED, font=("Segoe UI", 9, "bold"), relief="flat")
style.map("Treeview", background=[("selected", ACCENT_SOFT)], foreground=[("selected", TEXT_DARK)])

# =====================================================================
# END: Window Setup & Styling (Owner: Moaz)
# =====================================================================


# =====================================================================
# START: UI Layout & Widgets (Owner: Amgad)
# Builds the header, input form, action buttons, filter bar, and table.
# =====================================================================

# Header
header = tk.Frame(root, bg=BG_MAIN, padx=18, pady=14)
header.pack(fill=tk.X)
ttk.Label(header, text="Library Book Management", style="Title.TLabel").pack(anchor="w")
ttk.Label(header, text="Procedural Tkinter + ttk interface", style="Muted.TLabel").pack(anchor="w")

# Form card
form = ttk.Frame(root, style="Card.TFrame", padding=14)
form.pack(fill=tk.X, padx=18)

ttk.Label(form, text="Title").grid(row=0, column=0, sticky="w", padx=(0, 8), pady=5)
title_entry = ttk.Entry(form, width=32)
title_entry.grid(row=0, column=1, sticky="ew", padx=(0, 18), pady=5)

ttk.Label(form, text="Author").grid(row=0, column=2, sticky="w", padx=(0, 8), pady=5)
author_entry = ttk.Entry(form, width=32)
author_entry.grid(row=0, column=3, sticky="ew", pady=5)

ttk.Label(form, text="Category").grid(row=1, column=0, sticky="w", padx=(0, 8), pady=5)
category_entry = ttk.Entry(form, width=32)
category_entry.grid(row=1, column=1, sticky="ew", padx=(0, 18), pady=5)

ttk.Label(form, text="Code").grid(row=1, column=2, sticky="w", padx=(0, 8), pady=5)
code_entry = ttk.Entry(form, width=32)
code_entry.grid(row=1, column=3, sticky="ew", pady=5)

ttk.Label(form, text="Availability").grid(row=2, column=0, sticky="w", padx=(0, 8), pady=5)
availability_box = ttk.Combobox(form, values=["Available", "Unavailable"], state="readonly", width=29)
availability_box.set("Available")
availability_box.grid(row=2, column=1, sticky="ew", padx=(0, 18), pady=5)

form.columnconfigure(1, weight=1)
form.columnconfigure(3, weight=1)

# Actions row
btns = tk.Frame(root, bg=BG_MAIN, padx=18, pady=10)
btns.pack(fill=tk.X)

ttk.Button(btns, text="Add Book", style="Primary.TButton", command=on_add).pack(side=tk.LEFT, padx=(0, 8))
ttk.Button(btns, text="Edit", style="Action.TButton", command=on_edit).pack(side=tk.LEFT, padx=(0, 8))
ttk.Button(btns, text="Delete", style="Action.TButton", command=on_delete).pack(side=tk.LEFT, padx=(0, 8))
ttk.Button(btns, text="Check Availability", style="Action.TButton", command=on_check).pack(side=tk.LEFT)
ttk.Button(btns, text="Clear", style="Action.TButton", command=clear_inputs).pack(side=tk.RIGHT)

# Filter bar
filters = ttk.Frame(root, style="Card.TFrame", padding=10)
filters.pack(fill=tk.X, padx=18)

ttk.Label(filters, text="Search").pack(side=tk.LEFT, padx=(0, 6))
filter_keyword = ttk.Entry(filters, width=22)
filter_keyword.pack(side=tk.LEFT, padx=(0, 14))

ttk.Label(filters, text="Category").pack(side=tk.LEFT, padx=(0, 6))
filter_category = ttk.Entry(filters, width=16)
filter_category.pack(side=tk.LEFT, padx=(0, 14))

ttk.Label(filters, text="Status").pack(side=tk.LEFT, padx=(0, 6))
filter_availability = ttk.Combobox(filters, values=["All", "Available", "Unavailable"], state="readonly", width=13)
filter_availability.set("All")
filter_availability.pack(side=tk.LEFT, padx=(0, 14))

ttk.Button(filters, text="Apply", style="Action.TButton", command=on_filter).pack(side=tk.LEFT)

# Table card
table_frame = ttk.Frame(root, style="Card.TFrame", padding=6)
table_frame.pack(fill=tk.BOTH, expand=True, padx=18, pady=(12, 18))

columns = ("code", "title", "author", "category", "status")
book_table = ttk.Treeview(table_frame, columns=columns, show="headings", selectmode="browse")

book_table.heading("code", text="Code")
book_table.heading("title", text="Title")
book_table.heading("author", text="Author")
book_table.heading("category", text="Category")
book_table.heading("status", text="Availability")

book_table.column("code", width=105, anchor="w")
book_table.column("title", width=260, anchor="w")
book_table.column("author", width=190, anchor="w")
book_table.column("category", width=140, anchor="w")
book_table.column("status", width=120, anchor="center")

book_table.tag_configure("even", background="#FFFFFF")
book_table.tag_configure("odd", background="#F8FAFC")

scroll = ttk.Scrollbar(table_frame, orient="vertical", command=book_table.yview)
book_table.configure(yscrollcommand=scroll.set)

book_table.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
scroll.pack(side=tk.RIGHT, fill=tk.Y)

book_table.bind("<<TreeviewSelect>>", on_select)

# =====================================================================
# END: UI Layout & Widgets (Owner: Amgad)
# =====================================================================


# =====================================================================
# START: App Entry Point (Owner: Moaz)
# Loads saved books from JSON and starts the Tkinter event loop.
# =====================================================================

def main():
    global books
    books = load_books()
    refresh_list()
    root.mainloop()


if __name__ == "__main__":
    main()

# =====================================================================
# END: App Entry Point (Owner: Moaz)
# =====================================================================