class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        my_set = set()
        left = 0
        mx = 0

        for right in range(len(s)):
            # Jab tak duplicate element window me hai, left se hatao
            while s[right] in my_set:
                my_set.remove(s[left])
                left += 1

            my_set.add(s[right])
            mx = max(mx, right - left + 1)

        return mx