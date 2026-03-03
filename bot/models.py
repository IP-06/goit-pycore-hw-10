from collections import UserDict
from datetime import datetime, timedelta

class Field:
    def __init__(self, value):
        self.value = value
    
    def __str__(self):
        return str(self.value)

class Phone(Field):
    def __init__(self, value):
        if not (value.isdigit() and len(value) == 10):
            raise ValueError("Phone must contain 10 digits")
        super().__init__(value)

class Name(Field):
    def __init__(self, value):
        if not value:
            raise ValueError("Name can not be empty")
        super().__init__(value)

class Birthday(Field):
    def __init__(self, value):
        try:
            self.value = datetime.strptime(value, "%d.%m.%Y").date()
        except ValueError:
            raise ValueError("Invalid date format. Use DD.MM.YYYY")
    def __str__(self):
        return self.value.strftime("%d.%m.%Y")

class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []
        self.birthday = None
    
    def add_phone(self, phone):
        self.phones.append(Phone(phone))
    
    def remove_phone(self, phone):
        for p in self.phones:
            if p.value == phone:
                self.phones.remove(p)
                return True
        return False

    def find_phone(self, phone):
        for p in self.phones:
            if p.value == phone:
                return p
        return None
    
    def edit_phone(self, old_phone, new_phone):
        new_phone_obj = Phone(new_phone)
        for p in self.phones:
            if p.value == old_phone:
                self.phones.remove(p)
                self.phones.append(Phone(new_phone))
                return True
        return False
    
    def __str__(self):
        phones = "; ".join(p.value for p in self.phones)
        birthday_info = f", birthday: {self.birthday}" if self.birthday else ""
        return f"Contact name: {self.name.value}, phones: {phones}, birthday: {self.birthday}"

    def add_birthday(self, birthday_str):
        try:
            birthday = datetime.strptime(birthday_str, "%d.%m.%Y").date()
            self.birthday = Birthday(birthday_str)
        except ValueError:
            raise ValueError("Birthday must be in format DD.MM.YYYY")

class AddressBook(UserDict):
    def add_record(self, record):
        self.data[record.name.value] = record
    
    def find(self, name):
        return self.data.get(name)
    
    def delete(self, name):
        if name in self.data:
            del self.data[name]
    
    def get_upcoming_birthdays(self):
        upcoming_birthdays = []
        today = datetime.today().date()

        for record in self.data.values():
            if record.birthday is None:
               continue
            
            birthday = record.birthday.value 
            birthday_this_year = birthday.replace(year=today.year)

            if birthday_this_year < today:
                birthday_this_year = birthday_this_year.replace(year=today.year + 1)

            comparison_of_days = (birthday_this_year - today).days

            if 0 <= comparison_of_days <= 7:
                congratulation_date = birthday_this_year

                if congratulation_date.weekday() == 5: # Субота
                    congratulation_date += timedelta(days=2)
                elif congratulation_date.weekday() == 6: # Неділя
                    congratulation_date += timedelta(days=1)

                upcoming_birthdays.append({
                    "name": record.name.value,
                    "congratulation_date": congratulation_date.strftime("%d.%m.%Y")
                })
        return upcoming_birthdays