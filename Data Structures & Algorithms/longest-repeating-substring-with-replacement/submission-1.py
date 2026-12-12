class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        i = 0
        maxlen = 0
        seen = {}

        for j in range(len(s)):

            seen[s[j]] = seen.get(s[j], 0) + 1

            while (j - i + 1) - max(seen.values()) > k:

                seen[s[i]] -= 1
                i += 1

            maxlen = max(maxlen, j - i + 1)

        return maxlen
        