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

## Implementation Plan

| Step | Task |
|------|------|
| 1 | Implement brute-force for both problems to verify understanding |
| 2 | Implement optimized solutions (hash map / two pointers) |
| 3 | Test with provided examples and edge cases |
| 4 | Analyze and note time/space complexity for each |

### Edge Cases to Test
- **Two Sum:** negative numbers, target = 0, duplicate values
- **Squares:** all negatives, all positives, single element, zeros in array

---

## Files
- `two_sum.py` — solution for Problem 1
- `squares_of_sorted_array.py` — solution for Problem 2
