# EXAM GREEN 2026-11-28 | 4:32, first submit, no hints
# exam nov 28

# QUESTION
# merge in alternating order
# longer string the tail gets appended
# order always word1 then word 2
# thats it??

# RUNTIME: O(n) for each character
# MEMORY: O(n) new string of len n

# SOLVED: 4:32

class Solution:

    def mergeAlternately(self, word1: str, word2: str) -> str:

        merged = ""
        i = 0
        while i < len(word1) and i < len(word2):
            merged += word1[i] + word2[i]
            i += 1

        tail = word1[i:] or word2[i:]
        merged += tail
        return merged
        


        