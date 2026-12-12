"""lambda_functions.py - Demonstrates lambda expressions with sorted(), map(), and filter()."""


def main() -> None:
    # 1. Sorting tuples by a custom key (score descending, then name ascending)
    candidates = [("Riya", 88), ("Aarav", 95), ("Karan", 88), ("Meera", 79)]
    ranked = sorted(candidates, key=lambda item: (-item[1], item[0]))
    print("Ranked candidates:", ranked)

    # 2. map(): convert Celsius temperatures to Fahrenheit
    celsius = [0, 20, 37, 100]
    fahrenheit = list(map(lambda c: round((c * 9 / 5) + 32, 1), celsius))
    print("Fahrenheit       :", fahrenheit)

    # 3. filter(): keep only passing scores (>= 75)
    scores = [55, 78, 92, 68, 81, 49]
    passing = list(filter(lambda s: s >= 75, scores))
    print("Passing scores   :", passing)


if __name__ == "__main__":
    main()
