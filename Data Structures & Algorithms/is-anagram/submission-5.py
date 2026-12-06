class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        alp = [0]*26

        for i,j in zip(s,t):
            alp[ord(i) - ord('a')] += 1
            alp[ord(j) - ord('a')] -= 1
        
        for i in alp:
            if i != 0 :
                return False
        return True
        