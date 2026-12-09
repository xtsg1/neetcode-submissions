# GREEN 2026-12-09 | cold, alone, 7:54 | check passed, retired until cold sweep
# rep dec 9

# APPROACH
# sliding window
# validity condition is within the window there are no dupes
# efficient way is to use a set for the window
# if next character, a right pointer not a dupe, we can add it
# otherwise the left pointer has to be shrunken in, until no more dupes remain
# track longest window ever seen as max

# RT: O(n), MEM: O(n) for window size

# STEP
# z x y z x y z
#         l
#               r
# end behavior r extends beyond s but loop ends so its ok

# SOLVED COLD: 7:54 LETS GOOOOO


class Solution:

    def lengthOfLongestSubstring(self, s: str) -> int:

        longest = 0
        window = set()
        l = 0
        r = 0

        while r < len(s):

            if s[r] not in window:
                window.add(s[r])
                r += 1
            elif s[r] in window:
                window.remove(s[l])
                l += 1
            
            longest = max(longest, len(window))
        
        return longest

        