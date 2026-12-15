from collections import Counter

class Solution:
    def longestPalindrome(self, s: str) -> int:
        counts = Counter(s)
        length = 0
        has_middle = False

        for count in counts.values():
            length += (count // 2) * 2
            if count % 2 == 1:
                has_middle = True

        return length + has_middle