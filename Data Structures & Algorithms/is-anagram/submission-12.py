class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if not len(s)==len(t):
            return False 

        s=sorted(s)
        t=sorted(t)
        return s==t

        