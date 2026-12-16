class Solution:
    def is_alnum(self, char: str) -> bool:
      char_ord = ord(char)
      return (
        (ord("A") <= char_ord <= ord("Z")) or
        (ord("a") <= char_ord <= ord("z")) or
        (ord("0") <= char_ord <= ord("9"))
      )

    def to_lowercase(self, char: str) -> int:
      char_ord = ord(char)
      if (ord("A") <= char_ord <= ord("Z")):
        return char_ord + 32
        
      return char_ord

    def isPalindrome(self, s: str) -> bool:
        # Without using any inbuilt functions
        left, right = 0, len(s) - 1

        while left < right:
          while left < right and not self.is_alnum(s[left]):
            left += 1
          while left < right and not self.is_alnum(s[right]):
            right -= 1

          if self.to_lowercase(s[left]) != self.to_lowercase(s[right]):
            return False
          
          left += 1
          right -= 1
        
        return True