class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        """
        for this question, we want to return the top k most frequent elements in the nums array in any order
        what does this mean?
        nums = [1,2,2,3,3,3], k = 2
        the top 2 most frequesnt numbers are 2 and 3
        the naiev approach to this would be iterating over each of the nums, keep track of what you seen and how many times, and print the top k
        so 
        [0] * len(nums)
        [0,1,2,3,0,0]
        [[],[1]]
        """
        freq_counter = [[] for i in range(len(nums) +1 )]
        nums_seen_count = {}
        for num in nums:
            nums_seen_count[num] = nums_seen_count.get(num, 0) + 1
        for num, freq in nums_seen_count.items():
            freq_counter[freq].append(num)

        res = []
        for i in range(len(nums), -1, -1):
            if len(res) == k:
                break
            if len(freq_counter[i]) != 0:
                for num in freq_counter[i]:
                    res.append(num)
        return res

        