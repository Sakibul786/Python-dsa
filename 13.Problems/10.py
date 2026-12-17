# Given an array of non-negative integers representing
# the heights of vertical bars, calculate how much
# rainwater can be trapped between them.
#
# Example 1:
# Input: height = [4, 2, 0, 3, 2, 5]
# Output: 9
#
# Explanation:
# Trapped water = 0 + 2 + 4 + 1 + 2 + 0 = 9
#
# Example 2:
# Input: height = [3, 0, 2, 0, 4]
# Output: 7
#
# Approach: Two Pointers
# Use two pointers to traverse the array from both ends.
# Track the maximum height on the left and right sides.
# Calculate trapped water using the smaller boundary.


# Solution:

def trap_rain_water(height):

    if len(height) < 3:
        return 0

    left = 0
    right = len(height) - 1

    left_max = 0
    right_max = 0
    total_water = 0

    while left < right:

        if height[left] <= height[right]:

            # Update the maximum left boundary
            if height[left] >= left_max:
                left_max = height[left]
            else:
                total_water += left_max - height[left]

            left += 1

        else:

            # Update the maximum right boundary
            if height[right] >= right_max:
                right_max = height[right]
            else:
                total_water += right_max - height[right]

            right -= 1

    return total_water


# Test Cases

print(trap_rain_water([4, 2, 0, 3, 2, 5]))  # 9
print(trap_rain_water([3, 0, 2, 0, 4]))     # 7
print(trap_rain_water([1, 2, 3, 4]))        # 0
print(trap_rain_water([5, 0, 0, 0, 5]))     # 15
print(trap_rain_water([]))                  # 0


# Time Complexity: O(n)
# Space Complexity: O(1)
