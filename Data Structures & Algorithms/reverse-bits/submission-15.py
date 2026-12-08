# GREEN 2026-12-08 | 7-day review, cold, alone, 8:49, first submit | O(1) time, O(1) space | next: 21-day check
# rep dec 8

# APPROACH
# to reverse the bits
# we can just read 32 bits starting from the ones column
    # how to read? 
    # n & 1 means last bit is 1
# and bit shift right as we read them as to "consume them"
# then write to a new number starting with 0 and bitshift left
    # how to write?
    # | 1 will work here

# RT: O(1), MEM: O(1)

# SOLVED: 8:49

class Solution:

    def reverseBits(self, n: int) -> int:

        x = 0
        for _ in range(0, 32):

            x = x << 1

            if (n & 1) == 1:
                x = x | 1
            
            n = n >> 1
        
        return x
            



        