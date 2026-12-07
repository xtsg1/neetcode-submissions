# GREEN 2026-12-07 | 21-day review, cold, alone, 7:40 | O(m*n) = O(n^2) for a square grid, O(1) space | passed the 21-day check, retired until the cold sweep
# rep dec 7

# APPROACH
# the "trick" is to first transpose the matrix across the main diagonal then reverse the rows
# transpose
    # swap in place using m[i][j] = m[j][i]
    # only elements right of the diagonal gets swapped with their "complement?" 
    # if in row 0, only cols 1, and 2 need swapping
    # so columns r+1, r+2, r+n
# reverse rows
    # loop rows
    # .reverse

# RT: O(m*n), MEM: O(1) only pointers i think


# SOLVED: 7:40 with minor typo fixes

class Solution:

    def rotate(self, matrix: List[List[int]]) -> None:

        nrow = len(matrix)
        ncol = len(matrix[0])

        # transpose in place
        for i in range(nrow):
            for j in range(i + 1, (ncol)):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
        
        # reverse rows
        for i in range(nrow):
            matrix[i].reverse()


        