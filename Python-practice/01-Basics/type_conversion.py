"""type_conversion.py - Demonstrates implicit and explicit type conversions in Python."""


def main() -> None:
    # Implicit conversion (int + float -> float)
    count = 5
    bonus = 2.5
    total = count + bonus
    print(f"Implicit conversion: {count} + {bonus} = {total} ({type(total).__name__})")

    # Explicit conversions
    raw_score = "95"
    parsed_score = int(raw_score)
    percentage = float(parsed_score) / 100 * 100
    print(f"String to int/float: '{raw_score}' -> {parsed_score}, {percentage:.1f}%")

    # Converting between collections
    scores_list = [10, 20, 20, 30, 10]
    unique_scores = sorted(set(scores_list))
    print(f"List to unique sorted list: {scores_list} -> {unique_scores}")

    # Safe conversion using try/except
    inputs = ["120", "invalid", "45"]
    valid_numbers = []
    for item in inputs:
        try:
            valid_numbers.append(int(item))
        except ValueError:
            print(f"Skipping non-numeric value: '{item}'")
    print("Valid parsed numbers:", valid_numbers)


if __name__ == "__main__":
    main()
