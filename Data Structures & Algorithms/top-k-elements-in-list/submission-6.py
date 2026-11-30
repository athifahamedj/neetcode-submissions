import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # using the hashmap freq no matter what because it counts 
        # we can go for bucket sort but thats not very efficient
        # we can use heap aka binary heap (tree method)
        # we can call that by using heapq library
        freqs = {}
        for i in nums:
            freqs[i] = freqs.get(i, 0) + 1

        heap = []

        for nums, freq in freqs.items():
            heapq.heappush(heap,(freq, nums))
            if len(heap) > k :
                heapq.heappop(heap)

        return [nums for freq,nums in heap]

