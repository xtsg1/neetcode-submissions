# YELLOW 2026-11-29 | hint: typo spotted (rows.add twice) | O(m+n) space, follow-up wants O(1) | redo ~Dec 3

# QUESTION
# must be in-place
# if any element is 0
# that entire row and column gets nullified

# APPROACH
# we can read the whole array
# store a list of coords where indices were zero
# we can dedupe the rows/cols
# for those rows/cols we zero it out

# RT: O(n^2) because every element in a 2x2 accessed once
# MEM: O(n) need a list + set to store coords

# zeros = (0,0) (1,1)
# rows = 0, 1
# cols = 0, 1


# Solved: 9:51 with a hint to solve a typo

class Solution:

    def setZeroes(self, matrix: List[List[int]]) -> None:

        zeros = []
        for r in range(len(matrix)):
            for c in range(len(matrix[0])):
                if matrix[r][c] == 0:
                    zeros.append((r, c))

        rows = set()
        cols = set()
        for zero in zeros:
            rows.add(zero[0]) #sets auto dedupe
            cols.add(zero[1])
        
        for r in rows:
            matrix[r] = [0] * len(matrix[0])

        for c in cols:
            for row in matrix:
                row[c] = 0

        