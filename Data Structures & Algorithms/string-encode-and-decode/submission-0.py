class Solution:

    def encode(self, strs: List[str]) -> str:
      encoded_str = ""
      for st in strs:
        encoded_str += str(len(st)) + "#" + st
      
      return encoded_str

    def decode(self, s: str) -> List[str]:
      delimited_str = "#"
      strs = []
      index = 0

      while index < len(s):
        sub_index = index

        while s[sub_index] != "#": # We are guranteed to have the delimiter
          sub_index += 1

        length = int(s[index:sub_index]) #
        strs.append(s[sub_index + 1 : sub_index + 1 + length])
        index = sub_index + 1 + length
        
      return strs
