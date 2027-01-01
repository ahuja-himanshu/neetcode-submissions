class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
      # Using Dynamic Programming
      word_set = set(wordDict)
      s_length = len(s)
      dp = [False] * (s_length + 1)
      dp[0] = True

      for prefix_length in range(1, s_length + 1):
        for split_position in range(0, prefix_length):
          is_valid_left = dp[split_position]
          right_part = s[split_position:prefix_length]

          if is_valid_left and right_part in word_set:
            dp[prefix_length] = True
            break
        
      return dp[s_length]