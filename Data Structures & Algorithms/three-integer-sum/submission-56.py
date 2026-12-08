# GREEN 2026-12-08 | cold, alone, ~10 min, first submit | O(n^2) time, O(n) extra space | next: 7-day check
# pls no not again

# trick is x + y = -z

# RT: O(n^2), MEM: O(n) for extra set


# SOLVED 10m
class Solution:

    def threeSum(self, nums: List[int]) -> List[List[int]]:

        solutions = set()

        for i, z in enumerate(nums):
            target = -z
            seen = set() 
            for j in range(i+1, len(nums)):
                diff = target - nums[j]
                if diff in seen:
                    x = diff
                    y = nums[j]
                    triplet = tuple(sorted([x,y,z])) #dedupe
                    solutions.add(triplet)
                
                seen.add(nums[j])

        res = [] 
        for solution in solutions:
            res.append(list(solution))
        
        return res

            

        

                     


            
        