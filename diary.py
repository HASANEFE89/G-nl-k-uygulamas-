from datetime import date
from storage import load_entries, save_entries






def add_entry(text):
    """Add a new diary entry with today's date."""
    entries = load_entries()

    


    new_entry = {
        "date": str(date.today()), 
        "text": text
    }

    entries.append(new_entry)

    save_entries(entries)

    print("\n✅ Entry saved successfully!\n")




def list_entries():

    """Display all diary entries in a readable format."""

    entries = load_entries()

    if not entries:

        print("\n📭 No entries yet. Start writing!\n")

        return

    print("\n📖 Your Diary Entries")
    
    print("=" * 40)

    for entry in entries:

        print(f"📅 {entry['date']}")

        print(f"   {entry['text']}")

        print("-" * 40)

    print()  