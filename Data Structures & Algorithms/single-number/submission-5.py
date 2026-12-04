# GREEN 2026-12-04 | 7-day review, alone, 2:30 | next ~Dec 25
# rep dec 4

# APPORACH
# bit manipulation
# every integer appears twice except 1
# this require every number to cancel itself out
# O(n) rt and O(1) space ONLY
# to cancel self we can use XOR (^)
# 10101 ^ 10101 = 00000, 1110 ^ 1110 = 0000 yup
# so we loop through nums, use a running "sum" or "counter", xor every number against it
# by default the only one that isn't cancelled is the only unpaired number


# BOOM: done in 2:30

class Solution:

    def singleNumber(self, nums: List[int]) -> int:

        counter = 0
        for n in nums:
            counter = counter ^ n
        return counter
        