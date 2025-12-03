class Solution:
    def longestPalindrome(self, s: str) -> str:

        d = []
        for i in range(0, len(s)):
            for j in range(i + 1, len(s) + 1):
                f = s[i:j]
                if f == f[::-1]:
                    d.append(f)

        e=0
        c=""
        for i in d:
            if e< len(i):
                e=len(i)
                c=i
       
        return c