class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d = {}
        for num in nums:
            d[num] = d.get(num, 0) + 1

        # Ordina le chiavi di d in base alla loro frequenza (d[x]) dalla più alta alla più bassa
        ordinati = sorted(d, key=lambda x: d[x], reverse=True)
        
        # Prende i primi k elementi con lo slicing
        return ordinati[:k]