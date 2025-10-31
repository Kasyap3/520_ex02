"""
Baseline Tests from Exercise 1
These are the original benchmark tests provided with the problems
"""

import pytest
from solutions import *


class TestTwoSum:
    def test_basic(self):
        assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    
    def test_multiple_solutions(self):
        assert two_sum([3, 2, 4], 6) == [1, 2]
    
    def test_duplicates(self):
        assert two_sum([3, 3], 6) == [0, 1]


class TestPalindrome:
    def test_simple_palindrome(self):
        assert is_palindrome("racecar") == True
    
    def test_with_spaces(self):
        assert is_palindrome("A man a plan a canal Panama") == True
    
    def test_not_palindrome(self):
        assert is_palindrome("hello") == False
    
    def test_empty(self):
        assert is_palindrome("") == True


class TestFibonacci:
    def test_base_case_0(self):
        assert fibonacci(0) == 0
    
    def test_base_case_1(self):
        assert fibonacci(1) == 1
    
    def test_small(self):
        assert fibonacci(10) == 55
    
    def test_larger(self):
        assert fibonacci(15) == 610


class TestValidParentheses:
    def test_simple(self):
        assert is_valid("()") == True
    
    def test_multiple_types(self):
        assert is_valid("()[]{}") == True
    
    def test_nested(self):
        assert is_valid("{[]}") == True
    
    def test_invalid(self):
        assert is_valid("(]") == False


class TestReverseWords:
    def test_basic(self):
        assert reverse_words("hello world") == "world hello"
    
    def test_multiple_words(self):
        assert reverse_words("the sky is blue") == "blue is sky the"
    
    def test_single_word(self):
        assert reverse_words("hello") == "hello"


class TestMergeArrays:
    def test_basic(self):
        assert merge_arrays([1, 3, 5], [2, 4, 6]) == [1, 2, 3, 4, 5, 6]
    
    def test_different_lengths(self):
        assert merge_arrays([1, 2, 3], [4, 5, 6, 7, 8]) == [1, 2, 3, 4, 5, 6, 7, 8]
    
    def test_empty_arrays(self):
        assert merge_arrays([], [1, 2, 3]) == [1, 2, 3]


class TestFindMissing:
    def test_missing_middle(self):
        assert find_missing([3, 0, 1]) == 2
    
    def test_missing_end(self):
        assert find_missing([0, 1]) == 2
    
    def test_larger_array(self):
        assert find_missing([9, 6, 4, 2, 3, 5, 7, 0, 1]) == 8


class TestLongestSubstring:
    def test_basic(self):
        assert longest_substring("abcabcbb") == 3
    
    def test_all_same(self):
        assert longest_substring("bbbbb") == 1
    
    def test_complex(self):
        assert longest_substring("pwwkew") == 3


class TestBinarySearch:
    def test_found(self):
        assert binary_search([1, 2, 3, 4, 5], 3) == 2
    
    def test_not_found(self):
        assert binary_search([1, 2, 3, 4, 5], 6) == -1
    
    def test_first_element(self):
        assert binary_search([1, 2, 3, 4, 5], 1) == 0


class TestGroupAnagrams:
    def test_basic(self):
        result = group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
        assert len(result) == 3
        assert sorted(["eat", "tea", "ate"]) in [sorted(group) for group in result]
    
    def test_empty_strings(self):
        result = group_anagrams([""])
        assert result == [[""]]
    
    def test_single(self):
        result = group_anagrams(["a"])
        assert result == [["a"]]


# ===== IMPROVED TESTS =====

# Iteration 1
def test_single_char():
    assert is_palindrome("a") == True

def test_special_chars():
    assert is_palindrome("A man, a plan!") == True

def test_numbers():
    assert is_palindrome("12321") == True

def test_mixed():
    assert is_palindrome("Was it a car or a cat I saw?") == True

def test_not_palindrome_with_spaces():
    assert is_palindrome("hello world") == False

# Iteration 2
def test_single_char():
    assert is_palindrome("a") == True

def test_special_chars():
    assert is_palindrome("A man, a plan!") == True

def test_numbers():
    assert is_palindrome("12321") == True

def test_mixed():
    assert is_palindrome("Was it a car or a cat I saw?") == True

def test_not_palindrome_with_spaces():
    assert is_palindrome("hello world") == False

# Iteration 3
def test_single_char():
    assert is_palindrome("a") == True

def test_special_chars():
    assert is_palindrome("A man, a plan!") == True

def test_numbers():
    assert is_palindrome("12321") == True

def test_mixed():
    assert is_palindrome("Was it a car or a cat I saw?") == True

def test_not_palindrome_with_spaces():
    assert is_palindrome("hello world") == False
