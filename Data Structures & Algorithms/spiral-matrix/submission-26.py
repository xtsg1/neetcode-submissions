# YELLOW 2026-11-30 | hints: row/col indexing, negative bounds | redo ~Dec 4
# attempt 2

# APPROACH
# always moves in this order R > D > L > U
# how to detect boundaries 
# easy way is to keep a list of all coords pairs ever seen, if its in the set we must turn
    # this seen set cannot be longer than number of elements
# or if it hits an edge, how to do boundary detection?
    # ncol and nrow? for outer bound
    # for inner bound seen set should handle it

# RT: O(m*n)
# MEM: O(m*n) to store all the seen set

# solved: 37m with three hints
# 1. confusion of top left indexing on grids
# 2. myself didnt catch edge case of when coords step below 0
# 3. some fundamentals help on modulus

class Solution:

    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:

        steps = [
            [0,1], #R
            [1,0], #D
            [0,-1], #L
            [-1,0] #U
        ]
        n_row = len(matrix)
        n_col = len(matrix[0])
        n_element = n_row * n_col
        seen = set()
        r = 0
        c = 0
        orientation = 0
        res = []

        while len(seen) < n_element:

            res.append(matrix[r][c])  
            seen.add((r, c)) # add r,c coords to seen set

            nr = r + steps[orientation][0]
            nc = c + steps[orientation][1]

            if (nr >= n_row) or (nc >= n_col) or (nr < 0) or (nc < 0) or ((nr, nc) in seen):  # out of bound or already seen, ergo turn
                orientation = (orientation + 1) % 4  # mod wraps around
                nr = r + steps[orientation][0]
                nc = c + steps[orientation][1]
            
            r = nr
            c = nc
        
        return res
        

                
                






        








        