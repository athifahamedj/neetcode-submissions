class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        # we can do B.F in one by one checking takes lot of time
        # we can do searching by fixed sliding window and binary search
        # optimal should be the using sliding window by using hashset
        # k is the window limit that means we already satisfies abs condition
        # we using hashset
        seen = set()
        for i in range(len(nums)):
            if nums[i] in seen :
                return True
            seen.add(nums[i])

            if len(seen) > k:
                seen.remove(nums[i-k])
        return False


        