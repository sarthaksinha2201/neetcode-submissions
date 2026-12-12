class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        countElement = {}
        pairs = []
        for i in nums:
            if i in countElement:
                countElement[i] += 1
            else:
                countElement[i] = 1

        for value, count in countElement.items():
            pairs.append((count, value))

        pairs = sorted(pairs, reverse = True)

        result = []
        for i in range(k):
            result.append(pairs[i][1])

        return result
        