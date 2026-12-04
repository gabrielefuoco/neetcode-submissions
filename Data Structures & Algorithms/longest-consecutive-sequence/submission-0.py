class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        d={}
        num_set = set(nums)
        max_len=0
        for num in num_set:
            if num-1 not in num_set:
                lunghezza=1
                while(num+lunghezza) in num_set:
                    lunghezza+=1
                max_len = max(max_len, lunghezza)
        return max_len

