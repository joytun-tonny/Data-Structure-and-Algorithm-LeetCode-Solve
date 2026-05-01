class Solution:
    def maxArea(self, height):
        left = 0
        right = len(height) - 1
        max_water = 0

        while left < right:
            area = min(height[left], height[right]) * (right - left)
            max_water = max(max_water, area)
            if height[left] < height[right]:
                left += 1
            else:
                right -= 1

        return max_water


if __name__ == "__main__":
    test_cases = [
        ([1, 8, 6, 2, 5, 4, 8, 3, 7], 49),
        ([1, 1],                        1),
        ([4, 3, 2, 1, 4],              16),
        ([1, 2, 1],                     2),
        ([1, 2, 4, 3],                  4),
    ]

    solution = Solution()
    for height, expected in test_cases:
        result = solution.maxArea(height)
        status = "PASS" if result == expected else "FAIL"
        print("[{}] maxArea({}) = {}  (expected {})".format(status, height, result, expected))
