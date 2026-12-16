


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

    


        