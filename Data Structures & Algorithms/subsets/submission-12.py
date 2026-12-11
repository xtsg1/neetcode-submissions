# YELLOW 2026-12-10 | hint: both branches pass i+1 (each call has its own i) | redo ~Dec 14
# rep dec 10

# APPROACH
# the subset tree is as follows
# at every n the decision is whether that number is included or not into the current subset "path"
# use i counter which counts nums index as well as call stack height
# at each level of recursion index=height ++
# base case is when i == len(nums), append whatever is the current to the masterlist
# on the way back up (backtracking), remove that last element
# each level of stack promises: explore the case of appending, explore the case of ignoring
# how to deduplicate? any order means we can use tuples and sets

# RT: O(2^n), MEM: O(h), unsure... guessing

# solved: 23:22 but with hints on recurisve indexing and bookeeping of i and i+1 across layers of call stack


class Solution:

    def subsets(self, nums: List[int]) -> List[List[int]]:

        def dfs(i: int, nums: List[int], res: set[tuple[int]], cur: List[int]) -> None:

            if i == len(nums):
                subset = cur.copy()
                subset = tuple(subset)
                res.add(subset) #dedupes?
                return
            
            cur.append(nums[i])  # include
            dfs(i=i+1, nums=nums, res=res, cur=cur)
            cur.pop()            # ignore
            dfs(i=i+1, nums=nums, res=res, cur=cur)

            return
        
        res = set()
        dfs(i=0, nums=nums, res=res, cur=[])

        subsets = []
        for r in res:
            subsets.append(list(r))
        
        return subsets



        