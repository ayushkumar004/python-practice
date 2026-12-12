"""tuples.py - Demonstrates immutable tuples, unpacking, and returning multiple values."""


def min_max_average(numbers: list[int]) -> tuple[int, int, float]:
    """Return (minimum, maximum, average) as a tuple."""
    return min(numbers), max(numbers), sum(numbers) / len(numbers)


def main() -> None:
    coordinates = (28.6139, 77.2090)
    latitude, longitude = coordinates
    print(f"Location coordinates: lat={latitude}, lon={longitude}")

    # Single-element tuple requires a trailing comma
    single_item = ("Python",)
    print("Single-element tuple:", single_item, "| type:", type(single_item).__name__)

    marks = [78, 92, 85, 69, 95]
    low, high, avg = min_max_average(marks)
    print(f"Marks summary -> Min: {low}, Max: {high}, Avg: {avg:.2f}")

    # Tuples are hashable and can be used as dictionary keys
    grid_points = {(0, 0): "Origin", (1, 2): "Checkpoint"}
    print("Point at (1, 2):", grid_points[(1, 2)])


if __name__ == "__main__":
    main()
