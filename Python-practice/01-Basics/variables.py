"""variables.py - Variable assignment, naming conventions, multiple assignment, and swapping."""


def main() -> None:
    student_name = "Priya"
    roll_number = 204
    cgpa = 8.9
    is_placed = False

    print(f"Student: {student_name} | Roll: {roll_number} | CGPA: {cgpa} | Placed: {is_placed}")

    # Multiple assignment and tuple unpacking
    easy, medium, hard = 60, 45, 10
    total_solved = easy + medium + hard
    print(f"Problems solved -> Easy: {easy}, Medium: {medium}, Hard: {hard}, Total: {total_solved}")

    # Swapping two variables cleanly without a temporary variable
    first, second = 10, 25
    print(f"Before swap: first={first}, second={second}")
    first, second = second, first
    print(f"After swap : first={first}, second={second}")


if __name__ == "__main__":
    main()
