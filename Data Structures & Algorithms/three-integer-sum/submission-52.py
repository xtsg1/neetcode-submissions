# YELLOW 2026-11-29 | hint: pointed at y = nums[i] (should be j) | O(n^2) right | redo ~Dec 3
# rep nov 29

# QUESTION
# must find all triplets where they sum to 0
# x+y+z=0

# APPROACH
# x + y = -z
# so for each element z we must check if x+y equal -z
# so we need triplets set
# within the z loop we can use a seen dict to check same as twosum
    # we dont need index, only the number itself so no dict, just a set!
# valid triplets must be a sorted tuple so we can dedupe against the triplet set

# RT: O(n2)
# MEM: O(n)

# WALK:
# -1 0 1 2 -1 -4
#  i j

# seen = 0
# z=-1  y=0  x=1

# SOLVED: mixed up i/j index, 23:04

class Solution:

    def threeSum(self, nums: List[int]) -> List[List[int]]:

        triplets = set()

        for i, z in enumerate(nums):

            seen = set()

            for j in range(i+1, len(nums)):

                y = nums[j]    
                x = -z - y
                if x in seen:  #ergo x+y=-z, x+y+z=0
                    triplet = tuple(sorted([x,y,z])) #dedupe
                    triplets.add(triplet)
                seen.add(y)

        res = []
        for t in triplets:
            res.append(list(t)) 
        return res
            




        