# Library Management System

A desktop library management application in Python with a Tkinter GUI, built as team coursework for our Computer Science Technology program at ElSewedy University of Technology.

## What it does

- Add, edit and delete books. Each book has a code, title, author, category and availability status.
- Search by keyword, and filter by category or availability.
- Check whether a specific book is available.
- Stores everything in a local `books.json` next to the script, so the data survives restarts.

## Stack

Python 3, Tkinter (ttk) for the interface, JSON for storage. No third-party packages.

## How to run

```bash
python library_gui.py     # desktop app
python library_cli.py     # console version
```

`books.json` is created automatically on first run.

## Files

- `library_system.py` — the data layer: loading and saving JSON, validation, add/edit/delete, search and filter logic.
- `library_gui.py` — the Tkinter interface: table view, input form, buttons and event handlers.
- `library_cli.py` — the same features as a numbered console menu.

## Team

Built by a team of eight students:

- Moaz — JSON storage and persistence, GUI setup, window styling, app entry point
- Amgad — data entry and updates, UI layout and widgets, event handlers
- Osama — console display helpers
- Yassen — search and filter
- Foad — input validation and error handling
- Abdulrahman — CLI menu
- Mohamed Wahba — main controller and entry point
- Ahmed Amir — team member

The comments in the code mark the section each of the first seven worked on.
