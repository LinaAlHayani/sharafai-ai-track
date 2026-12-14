# Exercise 4 — Algorithm Efficiency
# Problem: Return the indices of two numbers that add up to the target.
# Optimized approach: Hash Map
# Time Complexity: O(N) average
# Space Complexity: O(N)

def two_sum(nums, target):
    seen = {}

    for i, num in enumerate(nums):
        complement = target - num

        if complement in seen:
            return [seen[complement], i]

        seen[num] = i

    return None


# Test Cases

# 1. Basic example
assert two_sum([2, 7, 11, 15], 9) == [0, 1]

# 2. Non-adjacent elements
assert two_sum([5, 1, 9, 4, 8], 13) == [0, 4]

# 3. Duplicate numbers
assert two_sum([3, 3], 6) == [0, 1]

# 4. Negative numbers
assert two_sum([-3, 4, 3, 90], 0) == [0, 2]

# 5. No valid pair
assert two_sum([1, 2, 3], 10) is None

# 6. Empty list
assert two_sum([], 5) is None

# 7. Single element cannot be reused
assert two_sum([3, 2, 5], 6) is None

# 8. Zero values
assert two_sum([0, 0, 1], 0) == [0, 1]


print("All tests passed!")
