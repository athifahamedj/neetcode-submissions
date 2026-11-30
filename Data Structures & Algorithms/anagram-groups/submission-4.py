class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # B.F would be sorting it and then comparing the word again
        # we can use hashmap with the finite freq array
        hashMap = {}
        # freq array
        for word in strs:
            count = [0] * 26
            for char in word :
                index = ord(char) - ord('a')
                count[index] += 1
            key = tuple(count)

            if key not in hashMap:
                hashMap[key] = []
            hashMap[key].append(word)

        return list(hashMap.values())
        # print()





        