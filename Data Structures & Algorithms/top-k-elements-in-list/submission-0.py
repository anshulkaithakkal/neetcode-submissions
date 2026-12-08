class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        count = {}

        for num in nums:
            if num not in count:
                count[num] = 0
            count[num] += 1

        pairs = sorted(count.items(), key=lambda p: p[1], reverse=True)
        return[num for num, freq in pairs[:k]]

        
        