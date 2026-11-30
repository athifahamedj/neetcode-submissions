class Solution:
    def romanToInt(self, s: str) -> int:
        roman = {
            "I": 1, "V": 5, "X": 10,
            "L": 50, "C": 100, "D": 500, "M": 1000
        }
        
        # check each romans, if the roman next to it is smaller we sub or we add
        res = 0
        for i in range(len(s)):
            # 10 < 50 = - 10
            # 50 < 1 = + 49
            # total so far 39
            # 1 < 10 = + 10
            # final total = 49
            if i+1 < len(s) and roman[s[i]] < roman[s[i + 1]] :
                res -=  roman[s[i]]
            else :
                res += roman[s[i]]
        return res
        # print(res)
       
