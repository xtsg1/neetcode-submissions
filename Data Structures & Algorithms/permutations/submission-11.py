# YELLOW 2026-12-17 | hints: decision = which number fills the next spot; loop over a copy | redo ~Dec 21
# rep dec 17

# APPROACH
# all possible permutations
# recursion but at each level what is the decision?
# start with one of the first nums
# so we have to reduce nums down at each step and add them back after like a bag and marbles
# then the pick from the leftovers
# base case is when nums is left empty
# promise at each call is to grab a num out, add it to current then pass on to next call


# RT: O(n * n!), MEM: O(h)

# TIME: 17:36

class Solution:

    def permute(self, nums: List[int]) -> List[List[int]]:


        def dfs(nums: List[int], current: List[int], res: List[List[int]]):

            if not nums:
                res.append(current.copy())
                return
            
            for n in nums.copy():
                current.append(n)
                nums.remove(n)  # unique elements allows this
                dfs(nums=nums, current=current, res=res)
                nums.append(n)
                current.remove(n)

        
        res = []
        dfs(nums=nums, current=[], res=res)
        return res
            







        