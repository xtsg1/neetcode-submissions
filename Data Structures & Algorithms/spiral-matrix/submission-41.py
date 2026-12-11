# GREEN 2026-12-11 | alone, 13:30, in-place marks = O(1) extra space | retired until cold sweep
# rep dec 11

# APPROACH
# step direction is always R D L U, use modulus to track
# after stepping, can mark path as crossed with a unusual symbol "#"
# turn at a border
# turn at a #
# look ahead 1 step

# RT: O(m * n), MEM: O(n) result list

# SOLVED: 13:30 minor typo self fixed

class Solution:

    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:

        steps = [
            [0, 1], #R
            [1, 0], #D
            [0, -1], #L
            [-1, 0], #U
        ]
        
        nrow = len(matrix)
        ncol = len(matrix[0])
        nelement = nrow * ncol
        direction = 0
        r, c = 0, 0
        res = []

        while len(res) < nelement:

            res.append(matrix[r][c])
            matrix[r][c] = "#" #overwrite

            nr = r + steps[direction][0]
            nc = c + steps[direction][1]

            # out of bounds condition
            if (nr >= nrow) or (nc >= ncol) or (nr < 0) or (nc < 0) or (matrix[nr][nc] == "#"):
                direction = (direction + 1) % 4 #change dir
                nr = r + steps[direction][0]
                nc = c + steps[direction][1]

            r, c = nr, nc
        
        return res


        