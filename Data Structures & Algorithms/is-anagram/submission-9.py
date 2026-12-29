class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if not len(s)==len(t):
            return False 

        s=sorted(s)
        t=sorted(t)
        return s==t

        a=True
        for i,w in enumerate(s):
            if s.count(w)!=t.count(w):
                a=False
                return a
        
        return a
        