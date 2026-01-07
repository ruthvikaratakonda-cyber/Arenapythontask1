import json
import os
from datetime import datetime


class NotesManager:
    def __init__(self, notes_file="data/notes.json"):
        self.notes_file = notes_file

        # Ensure data directory exists
        data_dir = os.path.dirname(self.notes_file)
        if data_dir:
            os.makedirs(data_dir, exist_ok=True)

        # Ensure notes file exists
        if not os.path.exists(self.notes_file):
            with open(self.notes_file, "w", encoding="utf-8") as file:
                json.dump([], file)

        self.notes = self.load_notes()

    # -------------------------------
    # Core file handling
    # -------------------------------
    def load_notes(self):
        with open(self.notes_file, "r", encoding="utf-8") as file:
            try:
                return json.load(file)
            except json.JSONDecodeError:
                return []

    def save_notes(self):
        with open(self.notes_file, "w", encoding="utf-8") as file:
            json.dump(self.notes, file, indent=4)

    # -------------------------------
    # Utility helpers
    # -------------------------------
    def _generate_id(self):
        if not self.notes:
            return 1
        return max(note["id"] for note in self.notes) + 1

    def _current_timestamp(self):
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # -------------------------------
    # CRUD operations
    # -------------------------------
    def view_notes(self):
        if not self.notes:
            print("No notes available.")
            return

        for note in self.notes:
            print("-" * 40)
            print(f"ID: {note['id']}")
            print(f"Title: {note['title']}")
            print(f"Created: {note['created_at']}")
            print(f"Content:\n{note['content']}")
        print("-" * 40)

    def add_note(self, title, content):
        note = {
            "id": self._generate_id(),
            "title": title,
            "content": content,
            "created_at": self._current_timestamp()
        }

        self.notes.append(note)
        self.save_notes()
        return note

    def search_notes(self, keyword):
        keyword = keyword.lower()
        return [
            note for note in self.notes
            if keyword in note["title"].lower()
            or keyword in note["content"].lower()
        ]

    def edit_note(self, note_id, new_title=None, new_content=None):
        for note in self.notes:
            if note["id"] == note_id:
                if new_title:
                    note["title"] = new_title
                if new_content:
                    note["content"] = new_content
                self.save_notes()
                return True
        return False

    def delete_note(self, note_id):
        for note in self.notes:
            if note["id"] == note_id:
                self.notes.remove(note)
                self.save_notes()
                return True
        return False

    def export_notes(self, export_path):
        with open(export_path, "w", encoding="utf-8") as file:
            for note in self.notes:
                file.write(f"ID: {note['id']}\n")
                file.write(f"Title: {note['title']}\n")
                file.write(f"Created: {note['created_at']}\n")
                file.write("Content:\n")
                file.write(note["content"])
                file.write("\n" + "=" * 50 + "\n")
