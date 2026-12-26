# Password Manager (Tkinter)

A lightweight desktop Password Manager built with Python and Tkinter. It generates strong random passwords, copies them straight to your clipboard, validates empty fields, and saves credentials locally.

## Features
- **Password Generator:** Creates random passwords using letters, numbers, and symbols.
- **Auto-Copy:** Automatically copies newly generated passwords to your clipboard via `pyperclip`.
- **Input Validation:** Shows an error popup if any field is left blank.
- **Confirmation Dialog:** Asks for confirmation before saving credentials to `password.txt`.

## Requirements
- Python 3
- `pyperclip` (install with `pip install pyperclip`)
- `tkinter` (usually included with Python)

## How to Run
1. Clone or download this repository.
2. Make sure `logo.png` is in the same folder as `main.py`.
3. Install the dependency:
   ```bash
   pip install pyperclip
