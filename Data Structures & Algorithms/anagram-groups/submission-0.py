class Solution:

    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d={}

        for word in strs:
            chiave="".join(sorted(word))
            if chiave not in d:
                d[chiave]=[]
            d[chiave].append(word)
        return list(d.values())