from function import parse_input, add_contact, change_contact, show_all, show_phone, find_contact, delete_contact, add_birthday, show_birthday, birthdays
from models import AddressBook

def main():
    book = AddressBook()
    print("Welcome to the assistant bot!")

    commands = {
        "hello": lambda _: "How can I help you?",
        "add": lambda args: add_contact(args, book),
        "change": lambda args: change_contact(args, book),
        "phone": lambda args: show_phone(args, book),
        "all": lambda args: show_all(book),
        "find": lambda args: find_contact(args, book),
        "delete": lambda args: delete_contact(args, book),
        "add-birthday": lambda args: add_birthday(args, book),
        "show-birthday": lambda args: show_birthday(args, book),
        "birthdays": lambda args: birthdays(book)
    }

    while True:
        user_input = input("Enter a command: ").strip()
        if not user_input:
            continue

        command, *args = parse_input(user_input)

        if command in ["close", "exit"]:
            print("Good bye!")
            break

        action = commands.get(command)

        if action:
            print(action(args))
        else:
            print("Invalid command.")

if __name__ == "__main__":
    main()