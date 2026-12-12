class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen_set = set(nums)
        best = 0

        for x in seen_set:
            if x - 1 not in seen_set:
                length = 1
                while x + length in seen_set:
                    length += 1
                best = max(length, best)    

        return best        
        