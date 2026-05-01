class Solution:
    def moveZeroes(self, nums):
        slow = 0
        for fast in range(len(nums)):
            if nums[fast] != 0:
                nums[slow] = nums[fast]
                slow += 1
        for i in range(slow, len(nums)):
            nums[i] = 0


if __name__ == "__main__":
    test_cases = [
        ([0, 1, 0, 3, 12], [1, 3, 12, 0, 0]),
        ([0],               [0]),
        ([1, 2, 3],         [1, 2, 3]),
        ([0, 0, 0],         [0, 0, 0]),
        ([0, 0, 1],         [1, 0, 0]),
        ([1, 0, 0, 0, 2],   [1, 2, 0, 0, 0]),
    ]

    solution = Solution()
    for nums, expected in test_cases:
        inp = list(nums)
        solution.moveZeroes(nums)
        status = "PASS" if nums == expected else "FAIL"
        print("[{}] moveZeroes({}) = {}  (expected {})".format(status, inp, nums, expected))
