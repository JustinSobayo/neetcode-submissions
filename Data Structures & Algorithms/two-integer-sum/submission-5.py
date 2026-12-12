class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        """
        for this type of question, the thing that i need to do is keep track of the numbers that i seen and look up the compliment in those seen numbers
        """
        nums_seen = {}
        for i,n in enumerate(nums):
            compliment = target - n
            if compliment in nums_seen:
                return [nums_seen[compliment], i]
            nums_seen[n] = i