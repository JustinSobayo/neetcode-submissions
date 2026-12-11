class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        """
        for this questoin, they want me to find the kth largest element in the array
        the kth largest element
        for example
        [2,3,1,5,4], k = 2
        the kth largest is 4 because 4 is the largest element
        my first though would be to iterate over the whole array and keep track of the 1st upt to kth largest elements
        the space complexity will be O(n) where n is the largest element in the array
        i would update all nth elements up to kth based on the number we seen
        or we can use a priority queue in this case
        where the top element is the largest element in the list
        no sorting
        heapify function does this for us
        nlogk
        """
        return heapq.nlargest(k, nums)[-1]
        