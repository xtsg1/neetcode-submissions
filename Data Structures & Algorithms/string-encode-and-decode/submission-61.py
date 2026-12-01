# GREEN 2026-11-30 | 7-day review, ~9 min | next ~Dec 21

class Solution:

    def encode(self, strs: List[str]) -> str:
        encoding = ""
        for s in strs:
            encoding = encoding + str(len(s)) + "%" + s
        return encoding


    def decode(self, s: str) -> List[str]:
        decoding = []
        i = 0
        while i < len(s):
            length = ""
            while s[i] != "%":
                length += s[i]
                i += 1
            length = int(length)
            start = i + 1         #  i    
            end = start + length  # %word
            word = s[start:end]
            decoding.append(word)
            i = end
        return decoding






