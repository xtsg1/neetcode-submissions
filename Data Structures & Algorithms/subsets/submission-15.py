# GREEN 2026-12-16 | 6:40, alone, first submit | check ~Dec 25
# rep dec 16

# APPROACH
# each number the decision is to include or not include
# keep a running candidate subset list
# append results at base case to the results
# base case is when index is at the end
# at each call stack, two branches
    # add the number 
    # ignore the number 

# RT: O(n * 2^n), MEM: O(h)
# SOLVED: 6m 40s

class Solution:

    def subsets(self, nums: List[int]) -> List[List[int]]:

        def dfs(i: int, nums: List[int], current: List[int], res: List[int]) -> None:

            if i >= len(nums):
                res.append(current.copy())
                return
            
            current.append(nums[i]) #add branch
            dfs(i=i+1, nums=nums, current=current, res=res)

            current.pop() #ignore branch
            dfs(i=i+1, nums=nums, current=current, res=res)
        
        res = []
        dfs(i=0, nums=nums, current=[], res=res)
        return res








        