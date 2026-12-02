"""Object-oriented registry classes for birthday tracking."""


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