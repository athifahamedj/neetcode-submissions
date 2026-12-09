class Solution:
    def minWindow(self, s: str, t: str) -> str:
        countT, countS = {}, {}
        for char in t :
            countT[char] = countT.get(char, 0) + 1
        have, need = 0, len(countT)
        res, reslen = [-1, -1], float("inf")
        l = 0
        for r in range(len(s)):
            char = s[r]
            countS[char] = countS.get(char, 0) + 1
            if char in countT and countT[char] == countS[char] :
                have+=1

            while have == need :
                if (r-l+1) < reslen :
                    reslen = r-l+1
                    res = [l, r]
                countS[s[l]] -= 1
                if s[l] in countT and countS[s[l]] < countT[s[l]]:
                    have -=1
                l+=1
        l,r = res
        return s[l:r+1] if reslen != float("inf") else ""


            
