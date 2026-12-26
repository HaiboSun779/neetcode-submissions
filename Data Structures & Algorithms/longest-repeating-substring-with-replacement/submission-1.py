class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        count = {}
        max_frep = 0
        longest = 0

        for right in range(len(s)):
            ch = s[right]
            count[ch] = count.get(ch, 0) + 1
            max_frep = max(max_frep, count[ch])

            while (right - left + 1) - max_frep > k:
                count[s[left]] -= 1
                left += 1
            longest = max((right - left + 1), longest)
        return longest