class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        ds1 = {}
        dsub = {}
        l, r = 0, len(s1) - 1

        for i in range(len(s1)):
            if s1[i] in ds1:
                ds1[s1[i]] += 1
            else:
                ds1[s1[i]] = 1

            if s2[i] in dsub:
                dsub[s2[i]] += 1
            else:
                dsub[s2[i]] = 1

        while r < len(s2):
            if dsub == ds1:
                return True

            # 1. Rimuovi il carattere che esce a sinistra PRIMA di fare l += 1
            dsub[s2[l]] -= 1
            if dsub[s2[l]] == 0:
                del dsub[s2[l]]
            l += 1

            # 2. Avanza r PRIMA di leggere il nuovo carattere entrante
            r += 1
            if r < len(s2):
                if s2[r] in dsub:
                    dsub[s2[r]] += 1
                else:
                    dsub[s2[r]] = 1

        return False