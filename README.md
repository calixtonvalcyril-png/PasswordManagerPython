# PC Password Manager (TXT)

A minimal desktop password manager (for PC) built with Python and Tkinter. It uses a simple plaintext CSV file (`data/passwords.txt`) as a temporary database.

Note: This is intended for learning and prototyping only; plaintext storage is not secure for real passwords.

## Features
- Add entries: site, username, password
- View existing entries in a table
- Plain CSV-backed storage at `data/passwords.txt`

## Requirements
- Python 3.9+ (Tkinter included with most Python installs)

## Setup
### (Optional) Create a virtual environment
- Windows (PowerShell):
  ```powershell
  python -m venv .venv
  .\.venv\Scripts\Activate.ps1
  ```
- macOS/Linux (bash):
  ```bash
  python3 -m venv .venv
  source .venv/bin/activate
  ```

Install dependencies (none required; Tkinter is stdlib). Keeping a `requirements.txt` for future additions:
```powershell
pip install -r requirements.txt
```

## Run
```powershell
python -m password_manager
```

The app will create `data/passwords.txt` on first run if it does not exist.
