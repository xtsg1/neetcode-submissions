# rep dec 5

# ATTEMPT
# how many 1 bits exist?
# first we need a way to check 1 bit, regular OR i think
# nope its the & operator against ...0001, everything else will 0 unless the last digit is a 1
# then we gotta bitshift it to the right and check again
# we do this 32 times, if its a small number the latter 0s wont be counted anyways

# RT: O(1), MEM: O(1)

# omg solved in 4:51!!!

class Solution:

    def hammingWeight(self, n: int) -> int:

        ones = 0
        for i in range(0, 32):

            if (n & 1) == 1:
                ones += 1

            n = n >> 1
        
        return ones

        