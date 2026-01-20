import csv
import re

INPUT_FILE = "emails.csv"
OUTPUT_FILE = "clean_emails.csv"


def is_valid_email(email):
    pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    return re.match(pattern, email)


def clean_emails():
    seen = set()
    cleaned_emails = []

    with open(INPUT_FILE, newline="", encoding="utf-8") as infile:
        reader = csv.DictReader(infile)

        for row in reader:
            email = row["email"].strip().lower()

            if email in seen:
                continue

            if not is_valid_email(email):
                continue

            seen.add(email)
            cleaned_emails.append(email)

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as outfile:
        writer = csv.writer(outfile)
        writer.writerow(["email"])

        for email in cleaned_emails:
            writer.writerow([email])

    print("Clean email list saved to", OUTPUT_FILE)


if __name__ == "__main__":
    clean_emails()
