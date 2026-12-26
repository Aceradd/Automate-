"""Extract email addresses from a .txt file and save them to another file.

Usage:
    python extract_emails.py                      # input.txt -> emails.txt
    python extract_emails.py notes.txt found.txt  # custom file names
"""
import os
import re
import sys

# name @ domain . extension (at least 2 letters)
EMAIL_PATTERN = re.compile(
    r"[A-Za-z0-9._%+-]+@(?:[A-Za-z0-9-]+\.)+[A-Za-z]{2,}"
)


def extract_emails(text):
    """Return unique emails in the order they first appear (case-insensitive)."""
    unique = {}
    for email in EMAIL_PATTERN.findall(text):
        unique.setdefault(email.lower(), email)
    return list(unique.values())


def main():
    input_file = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    output_file = sys.argv[2] if len(sys.argv) > 2 else "emails.txt"

    if not os.path.isfile(input_file):
        sys.exit(f"Error: '{input_file}' not found.")

    # Don't overwrite the source file by mistake
    if os.path.abspath(input_file) == os.path.abspath(output_file):
        sys.exit("Error: input and output files must be different.")

    with open(input_file, "r", encoding="utf-8", errors="replace") as f:
        emails = extract_emails(f.read())

    if not emails:
        print("No email addresses found.")
        return

    with open(output_file, "w", encoding="utf-8") as f:
        f.write("\n".join(emails) + "\n")

    print(f"Saved {len(emails)} email(s) to '{output_file}'.")


if __name__ == "__main__":
    main()
