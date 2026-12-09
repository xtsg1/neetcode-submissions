# GREEN 2026-12-09 | alone, 20:42 | next check ~Dec 21
# rep dec 9

# APPROACH
# read every element
# if there's a 0, mark 0 in row 0 or column 0 of that cell
# skip row 0 and column 0 because of edge case, do them independently
# do a 2nd pass and zero out any rows or columns where row0 and column0 contain a 0

# RT: O(n*m), MEM: O(1)

# SOLVED: 20:42, wiht some indexing glitches but pen and paper tracethrough i figured it out

class Solution:

    def setZeroes(self, matrix: List[List[int]]) -> None:

        nrow = len(matrix)
        ncol = len(matrix[0])
        row0_has_zero = False
        col0_has_zero = False

        if 0 in matrix[0]:
            row0_has_zero = True
        
        col0 = [row[0] for row in matrix]
        if 0 in col0:
            col0_has_zero = True
        
        for r in range(1, nrow):
            for c in range(1, ncol):
                if matrix[r][c] == 0:
                    matrix[0][c] = 0  #mark first column to zeroify
                    matrix[r][0] = 0
        
        for c in range(1, ncol):  #zeroify columns
            if matrix[0][c] == 0:
                for r in range(nrow):
                    matrix[r][c] = 0

        for r in range(1, nrow):  #zeroify rows
            if matrix[r][0] == 0:
                matrix[r] = [0 for _ in range(ncol)]
        
        if row0_has_zero: #rezeroify first row/col if needed
            matrix[0] = [0 for _ in range(ncol)]
        
        if col0_has_zero:
            for r in range(nrow):
                matrix[r][0] = 0
        
        
        

        
        