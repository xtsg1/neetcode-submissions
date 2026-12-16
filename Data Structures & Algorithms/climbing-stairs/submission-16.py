# RED 2026-12-15 | learning rep: approach walked through, loop written alone, 3 fixes given | cold check ~Dec 17



# RT: O(n), MEM: O(1)
class Solution:

    def climbStairs(self, n: int) -> int:

       i = 1
       j = 1

       for _ in range(0, n):

            tmp = j
            j = j + i
            i = tmp
    
       return i

    


        