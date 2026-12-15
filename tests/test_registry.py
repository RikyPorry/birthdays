"""Unit tests for Person, VIPContact, and BirthdayRegistry."""

import os
import unittest

from bdpackage.registry import BirthdayRegistry, Person, VIPContact


class TestRegistryModule(unittest.TestCase):
    """Test suite for bdpackage.registry classes and validation logic."""

    def setUp(self):
        """Create a temporary CSV file with valid and invalid records."""
        self.temp_filename = "test_birthdays_temp.csv"
        with open(self.temp_filename, mode="w", encoding="utf-8") as csv_file:
            csv_file.write("Name, Birthday, Notes\n")
            csv_file.write("Ada Lovelace, 12/10/1815,\n")
            csv_file.write("Donald Trump, 06/14/1946, US President\n")
            csv_file.write("Albert, 03/14/1879,\n")
            csv_file.write("Tim Berners-Lee, invalid-date, Inventor\n")

    def tearDown(self):
        """Remove the temporary CSV file if it exists."""
        if os.path.exists(self.temp_filename):
            os.remove(self.temp_filename)

    def test_smoke_person_and_vip(self):
        """Verify basic instantiation, getters, and __str__ formatting."""
        person = Person("Edsger Dijkstra", "11/05/1930")
        self.assertEqual(person.get_name(), "Edsger Dijkstra")
        self.assertEqual(person.get_birthday(), "11/05/1930")
        self.assertEqual(str(person), "Edsger Dijkstra's birthday is 11/05/1930.")

        vip = VIPContact("Tim Berners-Lee", "06/08/1955", "Inventor of the WWW")
        self.assertEqual(vip.get_name(), "Tim Berners-Lee")
        self.assertEqual(vip.get_birthday(), "06/08/1955")
        self.assertEqual(vip.notes, "Inventor of the WWW")
        self.assertIn("Tim Berners-Lee", str(vip))
        self.assertIn("Inventor of the WWW", str(vip))

    def test_static_validation_methods(self):
        """Verify validate_name and validate_date static methods."""
        self.assertTrue(BirthdayRegistry.validate_name("Albert Einstein"))
        self.assertFalse(BirthdayRegistry.validate_name("Albert"))
        self.assertFalse(BirthdayRegistry.validate_name("A1"))
        self.assertFalse(BirthdayRegistry.validate_name(""))

        self.assertTrue(BirthdayRegistry.validate_date("03/14/1879"))
        self.assertFalse(BirthdayRegistry.validate_date("14-03-1879"))
        self.assertFalse(BirthdayRegistry.validate_date("invalid-date"))

    def test_csv_loading(self):
        """Verify from_csv loads only valid rows and skips invalid ones."""
        registry = BirthdayRegistry.from_csv(self.temp_filename)
        self.assertEqual(len(registry.contacts), 2)
        self.assertEqual(registry.contacts[0].get_name(), "Ada Lovelace")
        self.assertEqual(registry.contacts[0].get_birthday(), "12/10/1815")
        self.assertEqual(registry.contacts[1].get_name(), "Donald Trump")
        self.assertIsInstance(registry.contacts[1], VIPContact)


if __name__ == "__main__":
    unittest.main()