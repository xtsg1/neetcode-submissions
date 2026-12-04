# RED 2026-12-03 | O(1) idea own; (0,0) fix given (first_row flag, row 0 last) | redo ~Dec 5
#rep dec 3

# APPROACH
# so step through all elements of matrix checking for 0
# upon finding a 0 we can store to a list of coords to zero
# or for O(1) solution what we can do is the first element of that given row/column we can zero
# this prevents us zeroing "further" col/rows and then causing recursive zeroing

# RT: O(n^2)
# MEM: O(1) for coords only and reusing elements

# Solved 18m largely with help from AI

class Solution:

    def setZeroes(self, matrix: List[List[int]]) -> None:

        first_row = 0 in matrix[0]

        for r in range(1, len(matrix)):
            for c in range(len(matrix[0])):
                if matrix[r][c] == 0:
                    matrix[r][0] = 0
                    matrix[0][c] = 0
        
        for r in range(1, len(matrix)):
            if matrix[r][0] == 0:
                matrix[r] = [0 for _ in range(len(matrix[0]))]
        
        for c in range(len(matrix[0])):
            if matrix[0][c] == 0:
                for row in matrix:
                    row[c] = 0
        
        if first_row:
            matrix[0] = [0 for _ in range(len(matrix[0]))]


        



        
        