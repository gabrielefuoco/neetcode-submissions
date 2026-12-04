from collections import Counter

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not t or len(s) < len(t):
            return ""

        d1 = Counter(t)
        d2 = {}

        have, need = 0, len(d1)
        res = [-1, -1]
        res_len = float("inf")
        l = 0

        for r in range(len(s)):
            c = s[r]
            d2[c] = d2.get(c, 0) + 1

            if c in d1 and d2[c] == d1[c]:
                have += 1

            while have == need:
                if (r - l + 1) < res_len:
                    res_len = r - l + 1
                    res = [l, r]

                d2[s[l]] -= 1
                if s[l] in d1 and d2[s[l]] < d1[s[l]]:
                    have -= 1
                l += 1

        best_l, best_r = res
        return s[best_l : best_r + 1] if res_len != float("inf") else ""