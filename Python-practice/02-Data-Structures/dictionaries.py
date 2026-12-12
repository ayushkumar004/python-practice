"""dictionaries.py - Demonstrates dictionary CRUD, frequency counting, and Counter."""

from collections import Counter


def count_frequencies(items: list[str]) -> dict[str, int]:
    freq: dict[str, int] = {}
    for item in items:
        freq[item] = freq.get(item, 0) + 1
    return freq


def main() -> None:
    student = {
        "name": "Isha",
        "branch": "Computer Science",
        "cgpa": 8.85,
        "skills": ["Python", "SQL", "Git"],
    }

    print("Student Name :", student["name"])
    print("Target Role  :", student.get("role", "Software Engineer (default)"))

    student["role"] = "Backend Intern"
    student["cgpa"] = 8.92
    print("Updated Dict :", student)

    # Frequency counting (manual dict vs built-in collections.Counter)
    languages = ["python", "java", "python", "sql", "java", "python"]
    print("Manual frequency count:", count_frequencies(languages))
    print("Counter top 2         :", Counter(languages).most_common(2))


if __name__ == "__main__":
    main()
