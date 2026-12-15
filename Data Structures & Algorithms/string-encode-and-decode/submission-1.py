class Solution:

    def encode(self, strs: List[str]) -> str:
      encoded_str = ""
      for st in strs:
        encoded_str += str(len(st)) + "#" + st
      
      return encoded_str

    def decode(self, s: str) -> List[str]:
      delimited_str = "#"
      strs = []
      index = 0 # tells us what position we are input string. As we are going character by character

      while index < len(s):
        sub_index = index # Second pointer as first character is going to be a number, and we need to find a delimited.

        while s[sub_index] != "#": # We are guranteed to have the delimiter
          sub_index += 1

        # We need to know from where the delimiter starts and where it ended, so index to sub_index. We need the length here
        length = int(s[index:sub_index])
        # Since sub_index is the delimiter, so we need character after that so we do sub_index + 1, and we need that length so that is we do sub_index + 1 + length and add that string to our array
        strs.append(s[sub_index + 1 : sub_index + 1 + length])
        # Once we get the first string, so we need to move to next string.
        index = sub_index + 1 + length
        
      return strs
