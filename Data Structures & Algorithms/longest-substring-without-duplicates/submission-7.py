class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        in_window = set()
        l = 0
        max_len = 0

        for r in range(len(s)):
            # Shrink from the left until s[r] is no longer a duplicate
            while s[r] in in_window:
                in_window.remove(s[l])
                l += 1
            
            # Add the current right character and update max_len
            in_window.add(s[r])
            max_len = max(max_len, r - l + 1)

        return max_len