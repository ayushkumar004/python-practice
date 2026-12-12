"""functions.py - Demonstrates function definitions, default arguments, *args, and **kwargs."""


def calculate_discount(price: float, discount_percent: float = 10.0) -> float:
    return price * (1 - discount_percent / 100)


def sum_all(*numbers: int) -> int:
    return sum(numbers)


def build_profile(name: str, **details: str) -> dict[str, str]:
    profile = {"name": name}
    profile.update(details)
    return profile


def main() -> None:
    print("Price after default 10% discount:", calculate_discount(1000))
    print("Price after custom 25% discount :", calculate_discount(1000, 25))
    print("Sum of 10, 20, 30, 40           :", sum_all(10, 20, 30, 40))

    profile = build_profile("Arjun", role="SDE Intern", city="Bengaluru")
    print("Candidate Profile               :", profile)


if __name__ == "__main__":
    main()
