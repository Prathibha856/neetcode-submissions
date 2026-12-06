
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s):
            return ""

        count_t = {}
        window = {}

        for char in t:
            count_t[char] = count_t.get(char, 0) + 1

        have = 0
        need = len(count_t)

        left = 0
        min_length = float('inf')
        result = ""

        for right in range(len(s)):
            char = s[right]

            window[char] = window.get(char, 0) + 1

            if char in count_t and window[char] == count_t[char]:
                have += 1

            while have == need:
                window_length = right - left + 1

                if window_length < min_length:
                    min_length = window_length
                    result = s[left:right + 1]

                left_char = s[left]
                window[left_char] -= 1

                if (left_char in count_t and
                    window[left_char] < count_t[left_char]):
                    have -= 1

                left += 1

        return result
