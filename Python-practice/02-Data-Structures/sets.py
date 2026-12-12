"""sets.py - Demonstrates uniqueness, membership checks, and set operations."""


def main() -> None:
    attendees_day1 = {"Aarav", "Meera", "Rohan", "Diya", "Aarav"}
    attendees_day2 = {"Meera", "Diya", "Kabir", "Neha"}

    print("Day 1 unique attendees:", sorted(attendees_day1))
    print("Day 2 unique attendees:", sorted(attendees_day2))

    # Set operations
    both_days = attendees_day1 & attendees_day2
    either_day = attendees_day1 | attendees_day2
    only_day1 = attendees_day1 - attendees_day2

    print("Attended both days :", sorted(both_days))
    print("All attendees      :", sorted(either_day))
    print("Only Day 1         :", sorted(only_day1))

    # Finding duplicate elements in a list using a set
    nums = [3, 5, 2, 3, 8, 5, 9]
    seen = set()
    duplicates = set()
    for n in nums:
        if n in seen:
            duplicates.add(n)
        seen.add(n)
    print("Duplicates found   :", sorted(duplicates))


if __name__ == "__main__":
    main()
