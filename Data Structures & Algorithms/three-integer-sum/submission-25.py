class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()
        for i in range(len(nums)):
            fixed = nums[i]
            if i > 0 and fixed == nums[i - 1]:
                continue
            l, r = i + 1, len(nums) - 1
            while l < r :
                total = fixed + nums[l] + nums[r]
                if total > 0 :
                    r-=1
                elif total < 0 :
                    l+=1
                else :
                    res.append([nums[l], nums[r], fixed])
                    l+=1
                    r-=1
                    # skip dupe
                    while l < r and nums[l] == nums[l-1]:
                        l+=1
        return res
                    



