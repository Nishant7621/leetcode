class Solution:
    def compress(self, chars: List[str]) -> int:

        characters = []
        frequency = []
        count = 1

        for i in range(1, len(chars)):

            if chars[i] == chars[i-1]:
                count += 1
                continue

            characters.append(chars[i-1])
            frequency.append(count)

            count = 1

        # Last group
        characters.append(chars[-1])
        frequency.append(count)

        # Merge characters and frequency
        result = []

        for i in range(len(characters)):
            result.append(characters[i])

            if frequency[i] > 1:
                result.extend(str(frequency[i]))

        chars[:] = result

        return len(result)