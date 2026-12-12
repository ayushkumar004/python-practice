"""list_operations.py - Array/list placement problems: two-sum, move zeros, and rotate array."""


def two_sum(nums: list[int], target: int) -> tuple[int, int] | None:
    """Return indices of two numbers that add up to target in O(n) time."""
    seen: dict[int, int] = {}
    for index, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return (seen[complement], index)
        seen[num] = index
    return None


def move_zeros_to_end(nums: list[int]) -> list[int]:
    """Return a new list with all zeros moved to the end while keeping relative order."""
    non_zeros = [x for x in nums if x != 0]
    zeros = [0] * (len(nums) - len(non_zeros))
    return non_zeros + zeros


def rotate_right(nums: list[int], k: int) -> list[int]:
    """Rotate list to the right by k steps."""
    if not nums:
        return nums
    k %= len(nums)
    return nums[-k:] + nums[:-k] if k else nums[:]


def main() -> None:
    arr = [2, 7, 11, 15]
    print("Two Sum (target=9)       :", two_sum(arr, 9))

    with_zeros = [0, 1, 0, 3, 12]
    print("Move Zeros to End        :", move_zeros_to_end(with_zeros))

    nums = [1, 2, 3, 4, 5]
    print("Rotate [1,2,3,4,5] by 2  :", rotate_right(nums, 2))


if __name__ == "__main__":
    main()
