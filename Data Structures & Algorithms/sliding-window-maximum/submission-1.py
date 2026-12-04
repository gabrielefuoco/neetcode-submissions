class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        res=[]
        heap=[]
        l=-k

        for r in range (len(nums)):
            l+=1
            heapq.heappush(heap, (-nums[r], r))
            if r>=k-1:
                while heap[0][1] < l:
                    heapq.heappop(heap)
                res.append(-heap[0][0])

        return res




