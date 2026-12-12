class Solution:
    def partition(self, s: str) -> list[list[str]]:
        result = []
        current = []

        def backtrack(start: int) -> None:
            # Everything has been used, so we found a complete partition.
            if start == len(s):
                result.append(current.copy())
                return

            # Try every substring that starts at `start`.
            for end in range(start, len(s)):
                piece = s[start:end + 1]

                # Only choose the piece if it is a palindrome.
                if piece != piece[::-1]:
                    continue

                current.append(piece)       # Make a choice
                backtrack(end + 1)          # Explore after that choice
                current.pop()               # Undo the choice

        backtrack(0)
        return result