# WARP.md

This file provides guidance to WARP (warp.dev) when working with code in this repository.

## Project Overview

A minimal desktop password manager built with Python and Tkinter that stores passwords in a plaintext CSV file (`data/passwords.txt`). This is a learning/prototype project and NOT intended for secure password storage.

## Development Commands

### Running the Application

```powershell
python -m password_manager
```

Run from the repository root. The app will automatically create `data/passwords.txt` on first launch.

### Virtual Environment Setup

Create and activate (optional but recommended):

```powershell
# Windows (PowerShell)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt
```

For macOS/Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Module Import Path

The application must be run as a module (`python -m password_manager`) from the repository root, not from within `src/`. This is because:
- The module is located at `src/password_manager/`
- Python needs to find the package via the module import system
- The application creates `data/passwords.txt` relative to the current working directory

### Building the Executable

Create a standalone .exe using PyInstaller:

```powershell
# Install PyInstaller (first time only)
pip install pyinstaller

# Build the executable
python -m PyInstaller --onefile --windowed --name "PasswordManager" --paths "src" run_app.py --clean
```

The executable will be created at `dist/PasswordManager.exe` (~10MB). It can run without Python installed.

**Note:** `run_app.py` is a standalone entry point that avoids relative import issues with the package's `__main__.py`.

## Code Architecture

### Module Structure

```
src/password_manager/
├── __init__.py       # Package version
├── __main__.py       # Entry point for -m execution
├── app.py            # Tkinter GUI and application logic
└── storage.py        # CSV file operations
```

### Key Components

**`storage.py` - TextStorage class**
- Handles all file I/O for `data/passwords.txt`
- Creates the data directory and file automatically on first use
- Uses naive CSV parsing (no escaping) - sufficient for prototype but vulnerable to commas in data
- Methods:
  - `list_entries()` returns List[Dict]
  - `add_entry(site, username, password)` appends to file
  - `update_entry(index, site, username, password)` modifies entry at index
  - `delete_entry(index)` removes entry at index
  - `_write_all_entries(entries)` rewrites entire file (used by update/delete)

**`app.py` - App class**
- Main Tkinter application with form and table views
- Form fields: site, username (plain), password (masked with `show="*"`, toggleable with "Show" checkbox)
- Treeview widget displays all entries in a scrollable table
- Edit/delete functionality: select rows and use "Edit Selected"/"Delete Selected" buttons, or double-click to edit
- `refresh_table()` reloads from storage and updates UI
- Editing mode changes "Add" button to "Update" and pre-fills form with selected entry

**Entry Point Flow**
1. `python -m password_manager` invokes `__main__.py`
2. `__main__.py` calls `main()` from `app.py`
3. `main()` creates Tk root, instantiates `App`, starts mainloop
4. `App.__init__()` initializes `TextStorage` and builds the UI

### Data Format

`data/passwords.txt` is a simple CSV with header row:
```
site,username,password
example.com,user@example.com,password123
```

- No escaping or quoting - commas in field values will break parsing
- UTF-8 encoding
- Git-ignored to prevent accidental password commits

### Important Notes for Modifications

- **No tests exist** - when adding features, consider adding a test suite
- **Security**: This is plaintext storage - never suggest using this for real passwords
- **CSV limitations**: Current implementation doesn't handle commas, quotes, or newlines in field values. If adding robust CSV support, use Python's `csv` module properly
- **UI is single-window**: All operations happen in one window with confirmation dialogs for deletion
- **Edit/Delete operations**: Rewrite the entire file on each modification (acceptable for small datasets)
