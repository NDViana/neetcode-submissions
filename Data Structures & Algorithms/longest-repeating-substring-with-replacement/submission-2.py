class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        char_count = {}
        left = 0
        max_freq = 0
        max_len = 0

        for right, c in enumerate(s):
            char_count[c] = char_count.get(c, 0) + 1
            max_freq = max(max_freq, char_count[c])

            # If replacements needed exceed k, shrink from the left
            while (right - left + 1) - max_freq > k:
                char_count[s[left]] -= 1
                left += 1

            max_len = max(max_len, right - left + 1)

        return max_len