class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        #my approach
        maxHeap = nums 
        heapq.heapify_max(maxHeap)
        for i in range(k): 
            res = heapq.heappop_max(maxHeap)
        return res
        
        # quick select approach 


