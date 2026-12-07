# YELLOW 2026-12-07 | first sight, 24:18, first submit | hints: for loop exists; one branch per remaining number, same question on a smaller list | O(n * n!) time, O(n) space besides output | redo ~Dec 11
# first attempt

# APPROACH
# all possible permutation which means order does matter
# maybe sets will mess us up because order matters actually
# it should append the permutation to the list of results
# tracking the height of the call stack? 
# each call layer must promise to loop through whats left of the nums, take out the first i, continue down the branch recursively

# RT: O(n!), MEM: O(n) for lists not sure....

# Solved: 24:18 OMG NO FUCKING WAY NO FUCKING WAY I JUST FUCKING SOLVED IT HOLY SHIT

class Solution:

    def permute(self, nums: List[int]) -> List[List[int]]:

        def dfs(nums: List[int], permutation: List[int], res: List[List[int]]) -> None:

            if not nums:
                res.append(permutation.copy())
                return
            
            for i, n in enumerate(nums):

                permutation.append(n)
                nums.pop(i) #rm n from list

                dfs(nums=nums, permutation=permutation, res=res)

                permutation.pop() #rm most recently added n
                nums.insert(i, n) #rebuild on the way back up the call stack??? 
        
        res = []
        dfs(nums=nums, permutation=[], res=res)
        return res

        