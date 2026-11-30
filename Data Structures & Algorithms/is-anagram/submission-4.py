class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # I can B.F by taking 1 ele from S and comparing all the ele in T soon
        # I can do optimal by using only array
        if len(s) != len(t):
            return False
        count = [0] * 26
        # we're using ord basically its a builtin to find the map the order

        for a,b in zip(s,t):
            count[ord(a) - ord('a')] +=1
            count[ord(b) - ord('a')] -=1
        
        for num in count:
            if num != 0:
                return False
            
        return True
        