class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        l, r = 0, 0
        f_length = 0

        if not s:
            return 0

        while r < len(s):

            if s[r] not in seen:
                seen.add(s[r])

            else:
                f_length = max(len(s[l:r]), f_length)
                while s[r] in seen:
                    seen.remove((s[l]))
                    l += 1
                seen.add(s[r])    

            f_length = max(len(s[l:r]) + 1, f_length)    
            r += 1
        return f_length        



        