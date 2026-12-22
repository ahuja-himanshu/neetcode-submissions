class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        close_to_open_parentheses = {
          ")": "(",
          "]": "[",
          "}": "{"
        }

        for char in s:
          if char in close_to_open_parentheses:
            if stack and stack[-1] == close_to_open_parentheses[char]:
              stack.pop()
            else:
              return False
          else:
            stack.append(char)
        
        return not stack