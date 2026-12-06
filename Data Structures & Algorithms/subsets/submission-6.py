# SEEN 2026-12-06 | video + shape hints, copy-at-leaf explained | cold redo ~Dec 8
# first attempt

# APPROACH
# loop through nums, decide whether or not to add n to set
# Each new n is a decision split
# one call within the recursive helper represents a split decision take or no take
# we reached the leaf once the call stack is = len(nums)
# we must add to a current subset when we take
# base case i = len(nums?)

# solved with lots of help 30m + conisder it seen

class Solution:

    def subsets(self, nums: List[int]) -> List[List[int]]:


        def dfs(i: int, nums: List, cur_subset: List, all_subsets: List[List]):

            #base case?
            if i >= len(nums):
                all_subsets.append(cur_subset.copy())
                return

            cur_subset.append(nums[i])   #add option
            dfs(i=i+1, nums=nums, cur_subset=cur_subset, all_subsets=all_subsets)
            cur_subset.pop() #skip option
            dfs(i=i+1, nums=nums, cur_subset=cur_subset, all_subsets=all_subsets)
            i += 1

        res = [] 
        dfs(i=0, nums=nums, cur_subset=[], all_subsets=res)
        return res
        





        