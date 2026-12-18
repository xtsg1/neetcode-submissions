# YELLOW 2026-12-18 | hint: while condition (l <= r) | redo ~Dec 22
# rep dec 18

# APPROACH
# start from the ends
# find midpoint
# check if target is larger or smaller
# move pointers accordingly

# RT: O(logn), MEM: O(1)

# WALK
# -1 0 2 4 6 8 
#        m
#        l  
#        r

class Solution:

    def search(self, nums: List[int], target: int) -> int:

        l = 0
        r = len(nums) - 1

        while l <= r:
            
            m = (l + r) // 2
            if nums[m] == target:
                return m
            elif nums[m] < target:
                l = m + 1
            elif nums[m] > target:
                r = m - 1
        
        return -1


        
