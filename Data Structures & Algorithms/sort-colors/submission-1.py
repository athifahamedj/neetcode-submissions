class Solution:
    def sortColors(self, nums: List[int]) -> None:
        # we take three vars: lowval, highval, curr val
        # low val to track 0, high val to track 2 , i traverse everything
        # if i meets 0, 2 its swap respective tracker and increments respectively
        low, high = 0, len(nums) - 1
        curr = 0
        # func to swap
        def swap(i, j) :
            temp = nums[i]
            nums[i] = nums[j]
            nums[j] = temp

        while curr <= high:
            if nums[curr] == 0:
                swap(low, curr)
                low+=1
            elif nums[curr] == 2:
                swap(curr, high)
                high -=1
                curr -=1
            
            curr+=1




