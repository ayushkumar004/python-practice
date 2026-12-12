"""conditionals.py - Demonstrates if-elif-else, logical operators, and conditional expressions."""


def evaluate_candidate(cgpa: float, coding_score: int, backlogs: int) -> str:
    if backlogs > 0:
        return "Not Eligible (Active backlogs)"
    if cgpa >= 8.0 and coding_score >= 80:
        return "Shortlisted for Direct Technical Interview"
    elif cgpa >= 7.0 and coding_score >= 65:
        return "Shortlisted for Online Assessment"
    else:
        return "Needs More Practice"


def main() -> None:
    candidates = [
        ("Ananya", 8.5, 88, 0),
        ("Rohan", 7.4, 70, 0),
        ("Karan", 8.2, 90, 1),
        ("Sneha", 6.5, 55, 0),
    ]

    for name, cgpa, score, backlogs in candidates:
        status = evaluate_candidate(cgpa, score, backlogs)
        print(f"{name:<8} -> {status}")

    # Ternary conditional expression
    marks = 74
    result = "Pass" if marks >= 40 else "Fail"
    print(f"Marks: {marks} -> Result: {result}")


if __name__ == "__main__":
    main()
