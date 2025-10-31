"""
Solutions from Exercise 1 - Code to be tested
These are the LLM-generated solutions we'll measure coverage on
"""

def two_sum(nums, target):
    """Problem 1: Two Sum"""
    num_dict = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in num_dict:
            return [num_dict[complement], i]
        num_dict[num] = i
    return []


def is_palindrome(s):
    """Problem 2: Palindrome Check"""
    s = ''.join(c for c in s if c.isalnum()).lower()
    return s == s[::-1]


def fibonacci(n):
    """Problem 3: Fibonacci Number"""
    if n == 0:
        return 0
    if n == 1:
        return 1
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


def is_valid(s):
    """Problem 4: Valid Parentheses"""
    stack = []
    bracket_map = {')': '(', '}': '{', ']': '['}
    for char in s:
        if char in bracket_map.values():
            stack.append(char)
        elif char in bracket_map.keys():
            if not stack or bracket_map[char] != stack.pop():
                return False
    return not stack


def reverse_words(s):
    """Problem 5: Reverse Words"""
    words = s.split()
    reversed_words = words[::-1]
    return ' '.join(reversed_words)


def merge_arrays(arr1, arr2):
    """Problem 6: Merge Sorted Arrays"""
    result = []
    i, j = 0, 0
    while i < len(arr1) and j < len(arr2):
        if arr1[i] < arr2[j]:
            result.append(arr1[i])
            i += 1
        else:
            result.append(arr2[j])
            j += 1
    result.extend(arr1[i:])
    result.extend(arr2[j:])
    return result


def find_missing(nums):
    """Problem 7: Find Missing Number"""
    n = len(nums)
    expected_sum = n * (n + 1) // 2
    actual_sum = sum(nums)
    return expected_sum - actual_sum


def longest_substring(s):
    """Problem 8: Longest Substring Without Repeating Characters"""
    if not s:
        return 0
    left = 0
    max_length = 0
    char_set = set()
    for right in range(len(s)):
        while s[right] in char_set:
            char_set.remove(s[left])
            left += 1
        char_set.add(s[right])
        max_length = max(max_length, right - left + 1)
    return max_length


def binary_search(arr, target):
    """Problem 9: Binary Search"""
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


def group_anagrams(strs):
    """Problem 10: Group Anagrams"""
    anagrams = {}
    for s in strs:
        sorted_str = "".join(sorted(s))
        if sorted_str in anagrams:
            anagrams[sorted_str].append(s)
        else:
            anagrams[sorted_str] = [s]
    return list(anagrams.values())
