class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # B.F method is taking one number and product except that onebyone
        # we can two arrays to find pre and post
        # or we can combine two arrays into one 
        output = [1]*len(nums)

        prefix = 1
        # print(list(range(len(nums))))
        for i in range(len(nums)):
            output[i] = prefix
            prefix = prefix * nums[i]
        # print(output)
        postfix = 1
        for i in range(len(nums) - 1, -1, -1):
            output[i] = output[i] * postfix
            postfix = postfix * nums[i]

        return output






        