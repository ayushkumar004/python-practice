"""string_operations.py - Demonstrates string slicing, palindrome check, anagram check, and word count."""


def is_palindrome(text: str) -> bool:
    cleaned = "".join(ch.lower() for ch in text if ch.isalnum())
    return cleaned == cleaned[::-1]


def are_anagrams(first: str, second: str) -> bool:
    normalize = lambda s: sorted(ch.lower() for ch in s if ch.isalnum())
    return normalize(first) == normalize(second)


def main() -> None:
    sample = "  Python Placement Prep  "
    stripped = sample.strip()
    print("Stripped       :", repr(stripped))
    print("Title Case     :", stripped.title())
    print("Word Count     :", len(stripped.split()))
    print("Replaced       :", stripped.replace("Prep", "Practice"))

    print("Palindrome 'RaceCar'             :", is_palindrome("RaceCar"))
    print("Anagrams ('listen', 'silent')    :", are_anagrams("listen", "silent"))
    print("Anagrams ('python', 'java')      :", are_anagrams("python", "java"))


if __name__ == "__main__":
    main()
