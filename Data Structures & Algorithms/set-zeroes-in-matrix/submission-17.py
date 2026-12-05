# YELLOW 2026-12-05 | hint: trace a 2x3 (column loop used len(matrix)) | redo ~Dec 9

# APPROACH
# check every element
# if it is a zero, for the first column, or row, use a marker of 0
# then loop over again, if first col or first row has a 0 that whole row/col gets zeroed
# row/col 0 checked independently so that 0,0 doesn't end up wiping both accidentally

# RT: O(m*n), MEM: O(1)

# Solved: 20:15 needed help finding a missing 0 so stupid

class Solution:

    def setZeroes(self, matrix: List[List[int]]) -> None:


        rowzero = False
        colzero = False

        if 0 in matrix[0]:
            rowzero = True

        col = [row[0] for row in matrix]
        if 0 in col:
            colzero = True
        
        for r in range(1, len(matrix)):
            for c in range(1, len(matrix[0])):
                if matrix[r][c] == 0:
                    matrix[0][c] = 0
                    matrix[r][0] = 0
        
        for r in range(1, (len(matrix))):
            if matrix[r][0] == 0:
                matrix[r] = [0] * len(matrix[0])
        
        for c in range(1, len(matrix[0])):
            if matrix[0][c] == 0:
                for r in range(len(matrix)):
                    matrix[r][c] = 0
        
        # finish by nulling first row/col
        if rowzero:
            matrix[0] = [0] * len(matrix[0])
        
        if colzero:
            for r in range(len(matrix)):
                matrix[r][0] = 0
        

        
        