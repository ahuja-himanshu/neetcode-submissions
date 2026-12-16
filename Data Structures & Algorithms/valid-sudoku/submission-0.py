from typing import List

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows_set, cols_set, box_set = [[set() for _ in range(9)] for _ in range(3)]

        for row in range(9):
          for col in range(9):
            if board[row][col] == ".":
              continue
            
            # Check if the number was encountered in either row, column or the box
            box_index = (row // 3) * 3 + (col // 3)

            if (board[row][col] in rows_set[row] or
                board[row][col] in cols_set[col] or
                board[row][col] in box_set[box_index]):
              return False
            
            # Mark them as seen
            rows_set[row].add(board[row][col])
            cols_set[col].add(board[row][col])
            box_set[box_index].add(board[row][col])
          
        return True