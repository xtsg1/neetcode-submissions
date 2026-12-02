# GREEN 2026-12-02 | review, first try, 7:26 | next ~Dec 23
# rep dec 2


# APPROACH
# two pointers from both sides
# skip anything non alphanumeric
# check equivalency for valid chars
# remember to lowercase
# twopointers will never crossover
 

# RT: O(n), MEM: O(1)

# STEPS

# r a c e c a r 
#   l      r   


# solved 7:26

class Solution:

    def isPalindrome(self, s: str) -> bool:


        l = 0
        r = len(s) - 1

        while l < r:

            if not s[l].isalnum():
                l += 1
                continue
            if not s[r].isalnum():
                r -= 1 
                continue
            
            if s[l].lower() != s[r].lower():
                return False
            
            l += 1
            r -= 1
        
        return True
        
                

        