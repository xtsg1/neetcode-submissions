# GREEN 2026-12-01 | 7-day review, alone, first submit, 12:36 | next ~Dec 22
# rep dec 1

# APPROACH
# the list is unsorted so going from l->r won't work
# the trick is for each number if a n-1 doesn't exist, then its a candidate for the start of a run
# we can set the list
# we can use the in keyword which is O(1) in the list
# we check if n+1 is in the set, keep going until the end of the run basically
# skip all thoses where n-1 in the set

# RT: see all nums, but skip ones that we check as part of a run so each element is really only accessed once O(n)
# MEM: we use a set so O(n)


# STEPS
# 2 20 4 10 3 4 5
# i

# n     =  2 3 4 5  6 ends
#length =  1 2 3 4  X


# SOLVED: 12:36 cold! no mistakes!

class Solution:

    def longestConsecutive(self, nums: List[int]) -> int:

        uniques = set(nums)
        longest = 0

        for i in range(len(nums)):

            n = nums[i]

            if (n-1) not in uniques:
                length = 0
                while n in uniques:
                    length += 1
                    n += 1
                    longest = max(length, longest)
            else:
                continue

        return longest


        