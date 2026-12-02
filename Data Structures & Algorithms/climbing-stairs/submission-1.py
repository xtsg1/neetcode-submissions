# RED 2026-12-02 | solved after rewatching the video | redo ~Dec 4
# rep dec 2

# APPROACH
# computing from the bottom up

# base case is at final step n. eg n = 10
# from step 9 there is 1 way up
# from step 8 there are 2 ways up



class Solution:

    def climbStairs(self, n: int) -> int:

        one = 1
        two = 1

        for i in range(n - 1):

            tmp = one
            one = one + two
            two = tmp
        
        return one

        