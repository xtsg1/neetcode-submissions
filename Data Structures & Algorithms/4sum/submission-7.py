# RED 2026-12-14 | exam: backtracking, not solved in 25 min; end-of-list stop, sort + skip-duplicates given after
# exam

# APPROACH
# how to do a + b + c + d = target?
# i suspect this is actually a backtracking problem
# its a decision tree, with height 4
# its not sorted so twopointer would never work
# they're all positive, so no negatives
# anything over n can be disqualified
# base case is: current list is >= 4
# or current sum is over target
# or current sum is equal to target (save)
# recursive decision is whether each number gets added yes/no


class Solution:

    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:

        def summate(
            i: int,
            current_list: List[int],
            current_sum: int,
            nums: List[int],
            target: int,
            res: List[List[int]],
        ) -> None:

            # base cases
            if len(current_list) >= 4:
                if current_sum == target:
                    res.append(current_list.copy())
                    return
                else:
                    return
            
            if i == len(nums):
                return
            
            current_list.append(nums[i]) #add element
            current_sum = sum(current_list)
                
            summate(
                i=i+1,
                current_list=current_list,
                current_sum=current_sum,
                nums=nums,
                target=target,
                res=res
            )
    
            current_list.pop() #ignore element
            current_sum = sum(current_list)
            while i + 1 < len(nums) and nums[i + 1] == nums[i]:   # goes HERE
                i += 1

            summate(
                i=i+1,
                current_list=current_list,
                current_sum=current_sum,
                nums=nums,
                target=target,
                res=res
            )
            return

        nums.sort()
        res = []
        summate(
            i=0,
            current_list=[],
            current_sum=0,
            nums=nums,
            target=target,
            res=res,
        )
        return res
    
            
    
        









            











        