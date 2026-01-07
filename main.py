import os
import shutil
from datetime import datetime

from calculator import Calculator
from notes_manager import NotesManager
from timer import Timer
from file_organizer import FileOrganizer


# ---------------- CALCULATOR ----------------
def calculator_menu():
    calc = Calculator()

    print("\nCALCULATOR")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")

    choice = input("Enter choice (1-4): ")

    try:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        if choice == "1":
            result = calc.add(a, b)
        elif choice == "2":
            result = calc.subtract(a, b)
        elif choice == "3":
            result = calc.multiply(a, b)
        elif choice == "4":
            result = calc.divide(a, b)
        else:
            print("Invalid choice")
            return

        print("Result:", result)

    except ValueError as e:
        print("Error:", e)


# ---------------- NOTES ----------------
def notes_menu():
    manager = NotesManager()

    print("\nNOTES MANAGER")
    print("1. View Notes")
    print("2. Add Note")
    print("3. Back")

    choice = input("Enter choice: ")

    if choice == "1":
        manager.view_notes()

    elif choice == "2":
        title = input("Enter note title: ")
        content = input("Enter note content: ")
        note = manager.add_note(title, content)

        print("Note added successfully!")
        print("Note ID:", note["id"])
        print("Created:", note["created_at"])

    elif choice == "3":
        return

    else:
        print("Invalid choice")


# ---------------- TIMER ----------------
def timer_menu():
    timer = Timer()

    print("\nTIMER")
    print("1. Stopwatch")
    print("2. Countdown")
    print("3. Back")

    choice = input("Enter choice: ")

    if choice == "1":
        timer.start_stopwatch()
        input("Press Enter to stop...")
        timer.stop_stopwatch()

    elif choice == "2":
        seconds = int(input("Enter seconds: "))
        timer.countdown(seconds)

    elif choice == "3":
        return

    else:
        print("Invalid choice")


# ---------------- FILE ORGANIZER ----------------
def file_organizer_menu():
    path = input("Enter directory path: ")
    organizer = FileOrganizer(path)
    organizer.organize()


# ---------------- BACKUP & RESTORE ----------------
def backup_notes():
    source = "data/notes.json"

    if not os.path.exists(source):
        print("No notes file to backup.")
        return

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_file = f"data/backups/notes_{timestamp}.json"

    shutil.copy(source, backup_file)
    print("Backup created successfully.")
    print("Backup file:", backup_file)


def restore_notes():
    backup_dir = "data/backups"

    if not os.path.exists(backup_dir):
        print("No backup directory found.")
        return

    backups = os.listdir(backup_dir)

    if not backups:
        print("No backups available.")
        return

    print("\nAvailable Backups:")
    for index, file in enumerate(backups, start=1):
        print(f"{index}. {file}")

    choice = input("Choose backup number to restore: ")

    try:
        choice = int(choice)
        selected_backup = backups[choice - 1]

        shutil.copy(
            os.path.join(backup_dir, selected_backup),
            "data/notes.json"
        )

        print("Notes restored successfully.")

    except (ValueError, IndexError):
        print("Invalid selection.")


def backup_menu():
    print("\nBACKUP & RESTORE")
    print("1. Backup Notes")
    print("2. Restore Notes")
    print("3. Back")

    choice = input("Enter choice: ")

    if choice == "1":
        backup_notes()
    elif choice == "2":
        restore_notes()
    elif choice == "3":
        return
    else:
        print("Invalid choice")


# ---------------- MAIN MENU ----------------
def main_menu():
    while True:
        print("\n==========================================")
        print("     PERSONAL PRODUCTIVITY SUITE")
        print("==========================================")
        print("1. Calculator Tool")
        print("2. Notes Manager")
        print("3. Timer & Stopwatch")
        print("4. File Organizer")
        print("5. Backup & Restore")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            calculator_menu()
        elif choice == "2":
            notes_menu()
        elif choice == "3":
            timer_menu()
        elif choice == "4":
            file_organizer_menu()
        elif choice == "5":
            backup_menu()
        elif choice == "6":
            print("Exiting program.")
            break
        else:
            print("Invalid choice")


# ---------------- START PROGRAM ----------------
if __name__ == "__main__":
    main_menu()
