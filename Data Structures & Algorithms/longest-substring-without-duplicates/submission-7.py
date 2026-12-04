class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        best=0
        l=0
        d=set()
        for r in range (len (s)):
            while s[r] in d:
                d.remove(s[l])
                l += 1
            if s[r] not in d:
                d.add(s[r])

            
            best=max(best,r - l + 1)



        return best
