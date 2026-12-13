class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        # seen = set()
        # for num in nums:
        #     if num in seen:
        #         return num
        #     seen.add(num)

        seen = [0] * len(nums)
        for num in nums:
            if seen[num]:
                return num
            seen[num] = 1
        return -1    

        