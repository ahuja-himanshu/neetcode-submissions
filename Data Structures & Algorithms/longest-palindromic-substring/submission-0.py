class Solution:
    def longestPalindrome(self, s: str) -> str:
      # Brute Force
      longest_palindrome = ""
      for start in range(len(s)):
        for end in range(start, len(s)):
          sub_string_1 = s[start:end + 1] # + 1 because python slicing does not include the last index. For ex: s[1:3] only takes from index 1 and index 2, it does not include index 3
          if (sub_string_1 == sub_string_1[::-1]) and (len(sub_string_1) > len(longest_palindrome)):
            longest_palindrome = sub_string_1
        
      return longest_palindrome