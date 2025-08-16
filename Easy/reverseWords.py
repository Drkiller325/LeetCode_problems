class Solution:
    def reverseWords(self, s: str) -> str:
        words = s.split()
        result = ""
        for i in range(len(words)-1, -1, -1):
            if i != 0:
                result += words[i] + " "
            else:
                result += words[i]
        return result