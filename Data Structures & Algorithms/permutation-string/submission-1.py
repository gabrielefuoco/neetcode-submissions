from collections import Counter

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        ds1 = Counter(s1)
        dsub = Counter(s2[:len(s1)])

        if ds1 == dsub:
            return True

        for r in range(len(s1), len(s2)):
            l = r - len(s1)

            dsub[s2[r]] += 1
            dsub[s2[l]] -= 1
            if dsub[s2[l]] == 0:
                del dsub[s2[l]]

            if ds1 == dsub:
                return True

        return False