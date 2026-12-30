class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
      # Brute force approach using HashSets
      rows = len(matrix)
      columns = len(matrix[0])
      zeros_row = set()
      zeros_column = set()

      # First traversal to identify any 0s in the original matrix and update them in the HashSets
      for row in range(rows):
        for column in range(columns):
          if matrix[row][column] == 0:
            zeros_row.add(row)
            zeros_column.add(column)
      
      # Second traversal to update the original matrix by looking at any 0s present in the HashSets
      for row in range(rows):
        for column in range(columns):
          if row in zeros_row or column in zeros_column:
            matrix[row][column] = 0

      # Brute force approach by copying the original matrix
      # rows = len(matrix)
      # columns = len(matrix[0])
      # copy_matrix = [row[:] for row in matrix]
      # for row in range(rows):
      #   for column in range(columns):

      #     # We check if the copy matrix has any original 0s in place
      #     if copy_matrix[row][column] == 0:
      #       # Then we update the row, column of the original matrix

      #       for target_row in range(rows):
      #         matrix[target_row][column] = 0

      #       for target_column in range(columns):
      #         matrix[row][target_column] = 0
