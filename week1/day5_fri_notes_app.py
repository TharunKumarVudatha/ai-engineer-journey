import json
import os

NOTES_FILE = "notes.json"

def load_notes():
    if not os.path.exists(NOTES_FILE):
        return []
    with open(NOTES_FILE, "r") as f:
        notes = json.load(f)
    return notes

def save_notes(notes):
    with open(NOTES_FILE, "w") as f:
        json.dump(notes, f, indent=2)

def add_note(notes):
    title = input("Title: ")
    text = input("Note: ")
    note = {"title": title, "text": text}
    notes.append(note)
    save_notes(notes)
    print("Saved!")

def list_notes(notes):
    if len(notes) == 0:
        print("No notes yet.")
        return
    
    for number, notes in enumerate(notes, start=1):
        print(f"{number}. {notes['title']}: {notes['text']}")

def delete_note(notes):
    list_notes(notes)
    number = int(input("Number of the note to delete: "))
    removed = notes.pop(number -1)
    save_notes(notes)
    print(f"Deleted '{removed['title']}'")

def main():
    notes = load_notes()
    print(f"Loaded {len(notes)} note(s) from {NOTES_FILE}")

    while True:
        print()
        print("1) Add Note 2) List Notes 3) Delete note 4) Quit")
        choice = input("Choose: ")

        if choice == "1":
            add_note(notes)
        elif choice == "2":
            list_notes(notes)
        elif choice == "3":
            delete_note(notes)
        elif choice == "4":
            print("Bye!")
        else: 
            print("Please type 1, 2, 3 or 4.")

if __name__ == "__main__":
    main()
