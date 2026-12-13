# exam

# APPROACH
# two pointers i think like palindrome
# characters at each location
# step inwards

# RT: O(n), MEM: O(1)

# SOLVED: 4:26

class Solution:

    def reverseString(self, s: List[str]) -> None:

        l = 0
        r = len(s) - 1

        while l < r:
            s[l], s[r] = s[r], s[l]
            l += 1
            r -= 1


        # s.reverse()   #lol





        """
        Do not return anything, modify s in-place instead.
        """
        