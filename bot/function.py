from models import AddressBook, Record

def input_error(func):
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError as e:
            return str(e) if str(e) else "Give me name and phone please."
        except KeyError:
            return f"Error: Contact not found"
        except IndexError:
            return f"Error: Not enough arguments."
        except Exception as e:
            return f"Unexpected error: {e}"
    return inner

def parse_input(user_input):
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args

@input_error
def add_contact(args, book):
    if len(args) < 2:
        raise ValueError("Give me name and phone please.")
    name, phone = args[0], args[1]
    record = book.find(name)
    if record is None:
        record = Record(name)
        book.add_record(record)

    record.add_phone(phone)
    return f"Contact {name} added."

@input_error
def change_contact(args, book):
    if len(args) < 3:
        raise ValueError("Give me name, old phone and new phone please.")
    name, old_phone, new_phone = args[0], args[1], args[2]
    record = book.find(name)
    if record is None:
        raise KeyError

    record.edit_phone(old_phone, new_phone)
    return f"Contact {name} updated."

@input_error
def show_phone(args, book):
    if len(args) < 1:
        raise IndexError
    name = args[0]
    record = book.find(name)
    if record is None:
        raise KeyError

    return str(record)

@input_error
def show_all(book):
    if not book.data:
        return "Contact list is empty."
    return "\n".join(str(record) for record in book.values())

@input_error
def find_contact(args, book):
    if len(args) < 1:
        raise IndexError
    name = args[0]
    record = book.find(name)
    if record:
        return str(record)
    raise KeyError

@input_error
def delete_contact(args, book):
    if len(args) < 1:
        raise IndexError
    name = args[0]
    record = book.find(name)
    if record:
        book.delete(name)
        return f"Contact {name} deleted."
    raise KeyError

@input_error
def add_birthday(args, book):
    if len(args) < 2:
        raise ValueError ("Give me name and birthday")
    name, birthday = args[0], args[1]
    record = book.find(name)
    if record is None:
        record = Record(name)
        book.add_record(record)

    record.add_birthday(birthday)
    return f"Birthday {name} added."

@input_error
def show_birthday(args, book):
    if len(args) < 1:
        raise IndexError
    name = args[0]
    record = book.find(name)
    if record.birthday:
      return f"{name}'s birthday: {record.birthday}"
    
    return f"No birthday set for {name}"

@input_error
def birthdays(book):
    upcoming = book.get_upcoming_birthdays()
    if not upcoming:
        return "No birthdays in the next 7 days."
    return "\n".join([f"{item['name']}: {item['congratulation_date']}" for item in upcoming])