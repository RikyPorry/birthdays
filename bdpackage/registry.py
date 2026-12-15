"""Object-oriented registry classes for birthday tracking."""

import csv
from datetime import datetime


class Person:
    """Represent a person with a name and a birthday."""

    def __init__(self, name, birthday):
        """Initialize a Person using public setter methods."""
        self.__name = None
        self.__birthday = None
        self.set_name(name)
        self.set_birthday(birthday)

    def get_name(self):
        """Return the person's name."""
        return self.__name

    def get_birthday(self):
        """Return the person's birthday."""
        return self.__birthday

    def set_name(self, name):
        """Set the person's name."""
        self.__name = name

    def set_birthday(self, birthday):
        """Set the person's birthday."""
        self.__birthday = birthday

    def __str__(self):
        """Return a readable string representation of the person."""
        return f"{self.__name}'s birthday is {self.__birthday}."


class VIPContact(Person):
    """Represent a VIP contact extending Person with extra notes."""

    def __init__(self, name, birthday, notes=""):
        """Initialize a VIPContact using Person.__init__ and store notes."""
        super().__init__(name, birthday)
        self.notes = notes

    def __str__(self):
        """Return person birthday string plus VIP notes."""
        base_str = super().__str__()
        return f"{base_str}  Notes: {self.notes}"


class BirthdayRegistry:
    """Manage a collection of Person and VIPContact objects."""

    def __init__(self, contacts=None):
        """Initialize the registry with an optional list of contacts."""
        self.contacts = list(contacts) if contacts is not None else []

    @staticmethod
    def validate_name(name_str):
        """Return True if name_str is a string > 3 stripped chars with a space."""
        if not isinstance(name_str, str):
            return False
        cleaned = name_str.strip()
        return len(cleaned) > 3 and (" " in cleaned)

    @staticmethod
    def validate_date(date_str):
        """Return True if date_str matches MM/DD/YYYY format."""
        if not isinstance(date_str, str):
            return False
        try:
            datetime.strptime(date_str.strip(), "%m/%d/%Y")
            return True
        except ValueError:
            return False

    @classmethod
    def from_csv(cls, csv_path):
        """Load valid Person and VIPContact records from a CSV file."""
        contacts = []
        with open(csv_path, mode="r", newline="", encoding="utf-8") as csv_file:
            reader = csv.reader(csv_file)
            next(reader, None)
            for row in reader:
                if not row or len(row) < 2:
                    continue
                name = row[0].strip()
                birthday = row[1].strip()
                notes = row[2].strip() if len(row) >= 3 and row[2].strip() else ""

                if not (cls.validate_name(name) and cls.validate_date(birthday)):
                    continue

                if notes:
                    contacts.append(VIPContact(name, birthday, notes))
                else:
                    contacts.append(Person(name, birthday))

        return cls(contacts)