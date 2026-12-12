"""loops.py - Demonstrates for/while loops, range(), enumerate(), break, and continue."""


def main() -> None:
    # 1. Multiplication table using for loop and range()
    number = 5
    print(f"Multiplication table of {number}:")
    for i in range(1, 6):
        print(f"  {number} x {i} = {number * i}")

    # 2. Iterating with index using enumerate()
    topics = ["Arrays", "Strings", "Hashing", "SQL"]
    print("\nStudy Checklist:")
    for idx, topic in enumerate(topics, start=1):
        print(f"  {idx}. {topic}")

    # 3. while loop: sum of digits of a number
    num = 5432
    temp = num
    digit_sum = 0
    while temp > 0:
        digit_sum += temp % 10
        temp //= 10
    print(f"\nSum of digits of {num}: {digit_sum}")

    # 4. FizzBuzz from 1 to 15 (skip multiples of 10 with continue demo)
    fizzbuzz = []
    for n in range(1, 16):
        if n % 15 == 0:
            fizzbuzz.append("FizzBuzz")
        elif n % 3 == 0:
            fizzbuzz.append("Fizz")
        elif n % 5 == 0:
            fizzbuzz.append("Buzz")
        else:
            fizzbuzz.append(str(n))
    print("FizzBuzz (1..15):", ", ".join(fizzbuzz))


if __name__ == "__main__":
    main()
