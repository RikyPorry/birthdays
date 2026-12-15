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