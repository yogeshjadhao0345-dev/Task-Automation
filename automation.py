"""
Task 3: Task Automation with Python Scripts
Three small automations in one menu-driven program:
  1. Move all .jpg files from one folder to another
  2. Extract email addresses from a .txt file and save them to another file
  3. Scrape the title of a fixed webpage and save it
Concepts used: os, shutil, re, requests, file handling.
"""

import os
import re
import shutil

try:
    import requests
except ImportError:  # requests is only needed for option 3
    requests = None

# ---------- Settings (change these as you like) ----------
SOURCE_FOLDER = "source_images"
DESTINATION_FOLDER = "moved_images"
EMAIL_INPUT_FILE = "sample_emails.txt"
EMAIL_OUTPUT_FILE = "extracted_emails.txt"
WEB_PAGE_URL = "https://example.com"
TITLE_OUTPUT_FILE = "page_title.txt"
# ---------------------------------------------------------


def move_jpg_files():
    """Move every .jpg/.jpeg file from SOURCE_FOLDER to DESTINATION_FOLDER."""
    if not os.path.isdir(SOURCE_FOLDER):
        print(f"Source folder '{SOURCE_FOLDER}' not found. Create it and add some .jpg files.")
        return

    os.makedirs(DESTINATION_FOLDER, exist_ok=True)
    moved = 0
    for filename in os.listdir(SOURCE_FOLDER):
        if filename.lower().endswith((".jpg", ".jpeg")):
            src = os.path.join(SOURCE_FOLDER, filename)
            dst = os.path.join(DESTINATION_FOLDER, filename)
            shutil.move(src, dst)
            print(f"Moved: {filename}")
            moved += 1
    print(f"\nDone. {moved} file(s) moved to '{DESTINATION_FOLDER}'.")


def extract_emails():
    """Find all email addresses in EMAIL_INPUT_FILE and save unique ones."""
    if not os.path.isfile(EMAIL_INPUT_FILE):
        print(f"Input file '{EMAIL_INPUT_FILE}' not found.")
        return

    with open(EMAIL_INPUT_FILE, "r", encoding="utf-8") as f:
        text = f.read()

    pattern = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"
    emails = sorted(set(re.findall(pattern, text)))

    with open(EMAIL_OUTPUT_FILE, "w", encoding="utf-8") as f:
        for email in emails:
            f.write(email + "\n")

    print(f"Found {len(emails)} unique email(s). Saved to '{EMAIL_OUTPUT_FILE}':")
    for email in emails:
        print(f"  {email}")


def scrape_title():
    """Download WEB_PAGE_URL, read its <title>, and save it to a file."""
    if requests is None:
        print("The 'requests' library is not installed. Run: pip install requests")
        return

    try:
        response = requests.get(WEB_PAGE_URL, timeout=10)
        response.raise_for_status()
    except requests.RequestException as error:
        print(f"Could not fetch the page: {error}")
        return

    match = re.search(r"<title[^>]*>(.*?)</title>", response.text, re.IGNORECASE | re.DOTALL)
    title = match.group(1).strip() if match else "No title found"

    with open(TITLE_OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(f"URL: {WEB_PAGE_URL}\nTitle: {title}\n")

    print(f"Page title: {title}")
    print(f"Saved to '{TITLE_OUTPUT_FILE}'")


def main():
    while True:
        print("\n" + "=" * 40)
        print("     TASK AUTOMATION TOOL")
        print("=" * 40)
        print("1. Move .jpg files to a new folder")
        print("2. Extract email addresses from a .txt file")
        print("3. Scrape a webpage title")
        print("4. Exit")

        choice = input("Choose an option (1-4): ").strip()
        print()

        if choice == "1":
            move_jpg_files()
        elif choice == "2":
            extract_emails()
        elif choice == "3":
            scrape_title()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3 or 4.")


if __name__ == "__main__":
    main()
