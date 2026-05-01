class Solution:
    def twoSum(self, nums, target):
        seen = {}
        for i, num in enumerate(nums):
            complement = target - num
            if complement in seen:
                return [seen[complement], i]
            seen[num] = i


if __name__ == "__main__":
    test_cases = [
        ([2, 7, 11, 15], 9,  [0, 1]),
        ([3, 2, 4],      6,  [1, 2]),
        ([3, 3],         6,  [0, 1]),
        ([-1, -2, -3],  -5,  [1, 2]),
        ([0, 4, 3, 0],   0,  [0, 3]),
    ]

    solution = Solution()
    for nums, target, expected in test_cases:
        result = solution.twoSum(nums, target)
        status = "PASS" if result == expected else "FAIL"
        print("[{}] twoSum({}, {}) = {}  (expected {})".format(status, nums, target, result, expected))
