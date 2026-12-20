# YELLOW 2026-12-20 | hint: while l <= r, l ends at the insert spot | redo ~Dec 24
# first attempt

# APPROACH
# so a regular binary search here
# so use l/r and midpoint (m) pointers
# but the end condition differs, if found we return the index
# if not found....
# wherever m is: larger values insert at m+1, if smaller insert at m

# RT: O(logn), MEM: O(1)

#target=10
# -1 0 2 4 6 8 
#          m        
#            l   
#            r

# solved 20:15, with help on l <= r

class Solution:

    def searchInsert(self, nums: List[int], target: int) -> int:

        l = 0
        r = len(nums) - 1
        m = 0

        while l <= r:

            m = (l + r) // 2

            if nums[m] == target:
                return m   # found!
            elif nums[m] < target:
                l = m + 1
            elif nums[m] > target:
                r = m - 1
        
        
        # this branch only if not found in binary search
        if nums[m] < target:
            return (m+1)
        elif nums[m] > target:
            return (m)









        