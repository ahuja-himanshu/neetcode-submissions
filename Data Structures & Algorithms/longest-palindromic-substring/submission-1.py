class Solution:
    def longestPalindrome(self, s: str) -> str:
      # Brute Force
      # longest_palindrome = ""
      # for start in range(len(s)):
      #   for end in range(start, len(s)):
      #     sub_string_1 = s[start:end + 1] # + 1 because python slicing does not include the last index. For ex: s[1:3] only takes from index 1 and index 2, it does not include index 3
      #     if (sub_string_1 == sub_string_1[::-1]) and (len(sub_string_1) > len(longest_palindrome)):
      #       longest_palindrome = sub_string_1
        
      # return longest_palindrome

      # Dynamic Programming Approach
      s_size = len(s)
      
      # Create DP table
      is_palindrome = [[False] * s_size for _ in range(s_size)]

      best_start = 0
      best_length = 1

      # Process shorter substrings
      for length in range(1, s_size + 1):
        for start in range(s_size - length + 1):
          end = start + length - 1

          # Different outer characters cannot form a palindrome
          if s[start] != s[end]:
            continue
          
          # Handle base cases
          if (length <= 2 or is_palindrome[start + 1][end - 1]):
            is_palindrome[start][end] = True

            if length > best_length:
              best_start = start
              best_length = length
        
      return s[best_start:best_start + best_length]