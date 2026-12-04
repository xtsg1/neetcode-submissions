# GREEN 2026-12-04 | alone, 19:52, first submit | next ~Dec 11
# rep dec 4

# APPROACH
# we always move first R>D>L>U and rotate back to #
# the boundaries are the l/w of the matrix
# and row/col 0/0 of the matrix
# turn at boundary
# or turn at a value that was seen before
# stop if every element has been traversed

# RT: O(m*n), MEM: O(n*m)

# Solved 19:52


class Solution:

    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:

        seen = set()
        nrow = len(matrix)
        ncol = len(matrix[0])
        nelement = nrow * ncol

        steps = [
            [0, 1],  #R
            [1, 0],  #D
            [0, -1], #L
            [-1, 0], #U
        ]
        direction = 0
        r, c = 0, 0
        res = []


        while len(seen) < nelement:

            seen.add((r,c))
            res.append(matrix[r][c])

            nr = r + steps[direction][0]
            nc = c + steps[direction][1]

            if (nr >= nrow) or (nc >= ncol) or (nr < 0) or (nc < 0) or (nr, nc) in seen:
                direction = (direction + 1) % 4
                nr = r + steps[direction][0]
                nc = c + steps[direction][1]
            
            r, c = nr, nc
        
        return res
        
                





                
        
