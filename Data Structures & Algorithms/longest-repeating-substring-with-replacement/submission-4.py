class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l =0
        seen = {}
        maxF = 0
        res  = 0
        for r in range(len(s)):
            seen[s[r]] = seen.get(s[r], 0) + 1
            maxF = max(maxF, seen[s[r]])
        
            if (r-l+1) - maxF > k:
                seen[s[l]] -= 1
                l += 1
            res = max(res, r-l+1)
        return res

        print(res)

        
            
        # print(maxF)




        