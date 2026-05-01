class Solution:
    def sortedSquares(self, nums):
        left = 0
        right = len(nums) - 1
        result = [0] * len(nums)
        pos = len(nums) - 1

        while left <= right:
            if abs(nums[left]) > abs(nums[right]):
                result[pos] = nums[left] * nums[left]
                left += 1
            else:
                result[pos] = nums[right] * nums[right]
                right -= 1
            pos -= 1

        return result


if __name__ == "__main__":
    test_cases = [
        ([-4, -1, 0, 3, 10], [0, 1, 9, 16, 100]),
        ([-7, -3, 2, 3, 11], [4, 9, 9, 49, 121]),
        ([-5, -3, -1],       [1, 9, 25]),
        ([1, 2, 3],          [1, 4, 9]),
        ([0],                [0]),
    ]

    solution = Solution()
    for nums, expected in test_cases:
        result = solution.sortedSquares(nums)
        status = "PASS" if result == expected else "FAIL"
        print("[{}] sortedSquares({}) = {}  (expected {})".format(status, nums, result, expected))
