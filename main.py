from diary import add_entry, list_entries




def show_menu():
    """Print the main menu options."""

    print("==========================")

    print("       📔 My Diary        ")

    print("==========================")

    print("1. Write new entry")

    print("2. View all entries")

    print("3. Exit")

    print("--------------------------")


def main():
    """Main loop — keeps the app running until the user exits."""

    print("\nWelcome to your Diary! 📝\n")

    while True:

        show_menu()

        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            
            text = input("\nWrite your entry:\n> ").strip()

            if text:

                add_entry(text)

            else:
                print("\n⚠️  Entry cannot be empty. Please try again.\n")

        elif choice == "2":

            list_entries()

        elif choice == "3":

            print("\nGoodbye! Keep writing! 👋\n")

            break  

        else:
            print("\n⚠️  Invalid option. Please enter 1, 2, or 3.\n")



if __name__ == "__main__":
    main()