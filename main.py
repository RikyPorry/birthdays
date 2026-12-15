"""Object-oriented CLI application to look up contacts from birthdays.csv."""

import argparse

from bdpackage.registry import BirthdayRegistry

CSV_PATH = "birthdays.csv"


def get_choices_from_registry(registry):
    """Extract valid first names and last names from registry contacts."""
    firstnames = []
    lastnames = []

    for contact in registry.contacts:
        parts = contact.get_name().split()
        if len(parts) >= 2:
            first = parts[0]
            last = " ".join(parts[1:])
            if first not in firstnames:
                firstnames.append(first)
            if last not in lastnames:
                lastnames.append(last)

    return firstnames, lastnames


def parse_args(valid_firstnames, valid_lastnames):
    """Parse required --firstname and --lastname CLI arguments."""
    parser = argparse.ArgumentParser(
        description="Look up a contact's birthday from the registry."
    )
    parser.add_argument(
        "--firstname",
        required=True,
        choices=valid_firstnames,
        help="Specify the first name of the contact (e.g., --firstname Albert)",
    )
    parser.add_argument(
        "--lastname",
        required=True,
        choices=valid_lastnames,
        help="Specify the last name of the contact (e.g., --lastname Einstein)",
    )
    return parser.parse_args()


def main():
    """Run the CLI birthday lookup using BirthdayRegistry."""
    registry = BirthdayRegistry.from_csv(CSV_PATH)
    valid_firstnames, valid_lastnames = get_choices_from_registry(registry)
    args = parse_args(valid_firstnames, valid_lastnames)

    target_name = f"{args.firstname} {args.lastname}"
    for contact in registry.contacts:
        if contact.get_name() == target_name:
            print(contact)
            return

    print(f"Sadly, we don't have {target_name}'s birthday.")


if __name__ == "__main__":
    main()