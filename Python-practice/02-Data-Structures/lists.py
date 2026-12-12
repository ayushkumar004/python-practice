"""lists.py - Demonstrates list operations, slicing, sorting, and list comprehensions."""


def main() -> None:
    scores = [72, 85, 90, 64, 88]
    print("Initial scores:", scores)

    scores.append(95)
    scores.insert(1, 79)
    print("After append & insert:", scores)

    removed = scores.pop()
    print(f"Popped last element ({removed}):", scores)

    # Slicing
    print("First three:", scores[:3])
    print("Reversed view:", scores[::-1])

    # List comprehension: filter >= 80 and sort descending
    high_scores = sorted([s for s in scores if s >= 80], reverse=True)
    print("High scores (>= 80, desc):", high_scores)

    # Squares of numbers 1..5
    squares = [n * n for n in range(1, 6)]
    print("Squares 1..5:", squares)


if __name__ == "__main__":
    main()
