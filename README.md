# LeetCode DSA Problem Plan

**Topic:** Arrays / Two Pointers  
**Difficulty:** Easy  
**Date:** 2026-05-01

---

## Problem 1 — Two Sum (LeetCode #1)

**Link:** https://leetcode.com/problems/two-sum/

### Problem Statement
Given an array of integers `nums` and an integer `target`, return indices of the two numbers such that they add up to `target`. You may assume exactly one solution exists, and you may not use the same element twice. You can return the answer in any order.

**Constraints:**
- `2 <= nums.length <= 10^4`
- `-10^9 <= nums[i] <= 10^9`
- `-10^9 <= target <= 10^9`
- Only one valid answer exists.

**Example 1:**
```
Input:  nums = [2, 7, 11, 15], target = 9
Output: [0, 1]
Explanation: Because nums[0] + nums[1] == 9, we return [0, 1].
```

**Example 2:**
```
Input:  nums = [3, 2, 4], target = 6
Output: [1, 2]
```

**Example 3:**
```
Input:  nums = [3, 3], target = 6
Output: [0, 1]
```

### Approach
Use a **hash map** to store each number and its index as you iterate.  
For each number, check if `target - num` already exists in the map.

**Steps:**
1. Create an empty hash map `seen = {}`.
2. Loop through `nums` with index `i`:
   - Compute `complement = target - nums[i]`.
   - If `complement` is in `seen`, return `[seen[complement], i]`.
   - Otherwise, store `seen[nums[i]] = i`.

**Time Complexity:** O(n)  
**Space Complexity:** O(n)

### Brute Force (to understand before optimizing)
- Two nested loops checking every pair → O(n²) time, O(1) space.

---

## Problem 2 — Squares of a Sorted Array (LeetCode #977)

**Link:** https://leetcode.com/problems/squares-of-a-sorted-array/

### Problem Statement
Given an integer array `nums` sorted in non-decreasing order, return an array of the squares of each number sorted in non-decreasing order.

**Constraints:**
- `1 <= nums.length <= 10^4`
- `-10^4 <= nums[i] <= 10^4`
- `nums` is sorted in non-decreasing order.

**Example 1:**
```
Input:  nums = [-4, -1, 0, 3, 10]
Output: [0, 1, 9, 16, 100]
Explanation: After squaring → [16, 1, 0, 9, 100], after sorting → [0, 1, 9, 16, 100]
```

**Example 2:**
```
Input:  nums = [-7, -3, 2, 3, 11]
Output: [4, 9, 9, 49, 121]
```

### Approach
Use the **two-pointer** technique. The largest squares come from either end of the sorted array (most negative or most positive values).

**Steps:**
1. Initialize `left = 0`, `right = len(nums) - 1`.
2. Create a result array of the same length; fill from the back using pointer `pos = len(nums) - 1`.
3. While `left <= right`:
   - Compare `abs(nums[left])` vs `abs(nums[right])`.
   - Place the larger square at `result[pos]`, move the corresponding pointer inward, decrement `pos`.
4. Return `result`.

**Time Complexity:** O(n)  
**Space Complexity:** O(n) — for the output array

### Brute Force (to understand before optimizing)
- Square every element, then sort → O(n log n) time.

---

## Problem 3 — Move Zeroes (LeetCode #283)

**Link:** https://leetcode.com/problems/move-zeroes/

### Problem Statement
Given an integer array `nums`, move all `0`s to the end while maintaining the relative order of the non-zero elements. You must do this **in-place** without making a copy of the array.

**Constraints:**
- `1 <= nums.length <= 10^4`
- `-2^31 <= nums[i] <= 2^31 - 1`

**Example 1:**
```
Input:  nums = [0, 1, 0, 3, 12]
Output: [1, 3, 12, 0, 0]
```

**Example 2:**
```
Input:  nums = [0]
Output: [0]
```

### Approach
Use a **slow/fast two-pointer** technique. `slow` tracks the position to place the next non-zero element.

**Steps:**
1. Initialize `slow = 0`.
2. Loop `fast` through the array:
   - If `nums[fast] != 0`, assign `nums[slow] = nums[fast]` and increment `slow`.
3. After the loop, fill `nums[slow:]` with zeros.

**Time Complexity:** O(n)  
**Space Complexity:** O(1) — in-place

### Brute Force (to understand before optimizing)
- Collect non-zeros into a new list, append zeros, copy back → O(n) time but O(n) space.

---

## Problem 4 — Container With Most Water (LeetCode #11)

**Link:** https://leetcode.com/problems/container-with-most-water/

### Problem Statement
You are given an integer array `height` of length `n`. There are `n` vertical lines where the two endpoints of the `i`th line are `(i, 0)` and `(i, height[i])`. Find two lines that together with the x-axis form a container that holds the most water. Return the maximum amount of water the container can store.

**Constraints:**
- `n == height.length`
- `2 <= n <= 10^5`
- `0 <= height[i] <= 10^4`

**Example 1:**
```
Input:  height = [1, 8, 6, 2, 5, 4, 8, 3, 7]
Output: 49
Explanation: Lines at index 1 (height 8) and index 8 (height 7) → min(8,7) * (8-1) = 49
```

**Example 2:**
```
Input:  height = [1, 1]
Output: 1
```

### Approach
Use **two pointers** starting at both ends. The area is `min(height[left], height[right]) * (right - left)`. Always move the pointer with the **shorter** height inward — moving the taller one can only decrease or keep area the same.

**Steps:**
1. Initialize `left = 0`, `right = len(height) - 1`, `max_water = 0`.
2. While `left < right`:
   - Compute `area = min(height[left], height[right]) * (right - left)`.
   - Update `max_water = max(max_water, area)`.
   - Move the shorter pointer inward.
3. Return `max_water`.

**Time Complexity:** O(n)  
**Space Complexity:** O(1)

### Brute Force (to understand before optimizing)
- Check every pair of lines → O(n²) time, O(1) space.

---

## Implementation Plan

| Step | Task |
|------|------|
| 1 | Implement brute-force for all problems to verify understanding |
| 2 | Implement optimized solutions (hash map / two pointers) |
| 3 | Test with provided examples and edge cases |
| 4 | Analyze and note time/space complexity for each |

### Edge Cases to Test
- **Two Sum:** negative numbers, target = 0, duplicate values
- **Squares:** all negatives, all positives, single element, zeros in array
- **Move Zeroes:** all zeros, no zeros, single element, zeros at end already
- **Container With Most Water:** two elements, all equal heights, ascending/descending heights

---

## Files
- `two_sum.py` — solution for Problem 1
- `squares_of_sorted_array.py` — solution for Problem 2
- `move_zeroes.py` — solution for Problem 3
- `container_with_most_water.py` — solution for Problem 4
