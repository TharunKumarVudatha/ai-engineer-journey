import json
import os
import time

NOTES_FILE = "notes.json"

def load_notes():
    if not os.path.exists(NOTES_FILE):
        return []

    try: 
        with open(NOTES_FILE, "r") as f:
            notes = json.load(f)
    except json.JSONDecodeError:
        print(f"Warning: {NOTES_FILE} is broken. Starting with no notes.")
        return []

    if not isinstance(notes, list):
        print(f"Warning: {NOTES_FILE} has the wrong shape. Starting with no notes.")
        return []

    return notes

def save_notes(notes):
    try: 
        with open(NOTES_FILE, "w") as f:
            json.dump(notes, f, indent=2)
    except OSError as error:
        print("Could not save notes:", error)

def add_note(notes):
    title = input("Title: ").strip()
    if title == "":
        print("Title can't be empty.")
        return
    text = input("Note: ")
    notes.append({"title": title, "text": text})
    save_notes(notes)
    print("Saved!")

def list_notes(notes):
    if len(notes) == 0:
        print("No notes yet.")
        return
    for number, note in enumerate(notes, start=1):
        print(f"{number}. {note.get('title', '?')}: {note.get('text', '')}")

def delete_note(notes):
    list_notes(notes)
    if len(notes) == 0:
        return

    answer = input("Number of the note to delete: ")

    try: 
        number = int(answer)
        removed = notes.pop(number -1)
    except ValueError:
        print(f"'{answer}' is not a number.")
        return
    except IndexError:
        print(f"There is no note number {answer}.")
        return
    save_notes(notes)
    print(f"Deleted '{removed.get('title', '?')}")

def run_notes_app():
    notes = load_notes()
    print(f"Loaded {len(notes)} note(s).")
    while True:
        print()
        print("1)Add 2) List 3) Delete 4) Back to main menu")
        choice = input("Choose: ").strip()
        if choice == "1":
            add_note(notes)
        elif choice == "2":
            list(notes)
        elif choice == "3":
            delete_note(notes)
        elif choice == "4":
            break
        else: 
            print("Please type 1, 2, 3 or 4.")



def time_lookups(size=100_000, searches=1_000):
    print(f"Building a list and a dict with {size:,} items...")

    my_list = list(range(size))
    my_dict = {n: True for n in range(size)}

    targets = [size -1 -i for i in range(searches)]

    start = time.perf_counter()
    for t in targets:
        found = t in my_list
    list_seconds = time.perf_counter() - start

    start = time.perf_counter()
    for t in targets:
        found = t in my_dict
    dict_seconds = time.perf_counter() - start

    print(f"List: {list_seconds:.4f} seconds for {searches:,} lookups")
    print(f"Dict: {dict_seconds:.6f} seconds for {searches:,} lookups")
    if dict_seconds > 0:
        print(f"Dict was about {list_seconds / dict_seconds:,.0f}x faster.")
    print("Lesson: if you check 'is X in here?' a lot, use a dict or a set.")

def main():
    while True:
        print()
        print("=== Saturday ===")
        print("1) Crash-proof notes app  2) List vs dict timing 3) Quit")
        choice = input("Choose: ").strip()
        if choice == "1":
            run_notes_app()
        elif choice == "2":
            time_lookups()
        elif choice == "3":
            print("Bye!")
            break
        else: 
            print("Please type 1, 2 or 3.")

if __name__ == "__main__":
    main()