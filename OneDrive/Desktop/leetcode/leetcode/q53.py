def maxSubArray(nums):
    current = nums[0]
    maximum = nums[0]

    for n in nums[1:]:
        current = max(n, current + n)
        maximum = max(maximum, current)

    return maximum

nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]

print(maxSubArray(nums))