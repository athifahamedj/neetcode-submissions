class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        hashMap = {}
        for word in strs:
            alpha = [0] * 26
            for char in word :
                alpha[ord(char) - ord('a')] +=1 
            
            key = tuple(alpha)

            if key not in hashMap:
                hashMap[key] = []
        
            hashMap[key].append(word)

        
        return list(hashMap.values())