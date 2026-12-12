class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        """
        for this question, at every index i want to find the product of every element execpt for the element at that index
        iterate over the array and keep track of the prefill product
        iterate backwards and multiply that prefill by the postfill
        """
        output = [1 for i in range(len(nums))]
        pre = 1
        for i in range(len(nums)):
            output[i] *= pre
            pre *= nums[i]
        post = 1
        for i in range(len(nums) - 1, -1, -1):
            output[i] *= post
            post *= nums[i]
        return output



        