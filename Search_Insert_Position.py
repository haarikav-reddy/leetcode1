class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:

        left = 0
        right = len(nums) - 1

        # Binary search
        while left <= right:

            mid = (left + right) // 2

            # Target found
            if nums[mid] == target:
                return mid

            elif nums[mid] < target:
                left = mid + 1

            else:
                right = mid - 1

        # Return the insertion position
        return left


# Create Solution object
obj = Solution()

# Example 1
nums = [1, 3, 5, 6]
target = 5

print("Example 1")
print("Input:", nums)
print("Target:", target)
print("Output:", obj.searchInsert(nums, target))

# Example 2
nums = [1, 3, 5, 6]
target = 2

print("\nExample 2")
print("Input:", nums)
print("Target:", target)
print("Output:", obj.searchInsert(nums, target))

# Example 3
nums = [1, 3, 5, 6]
target = 7

print("\nExample 3")
print("Input:", nums)
print("Target:", target)
print("Output:", obj.searchInsert(nums, target))

# Example 4
nums = [1, 3, 5, 6]
target = 0

print("\nExample 4")
print("Input:", nums)
print("Target:", target)
print("Output:", obj.searchInsert(nums, target))