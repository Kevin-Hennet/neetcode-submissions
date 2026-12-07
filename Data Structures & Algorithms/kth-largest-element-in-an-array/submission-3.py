class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # my approach
        #maxHeap = nums 
        #heapq.heapify_max(maxHeap)
        #for i in range(k): 
        #    res = heapq.heappop_max(maxHeap)
        #return res
        
        # quick select approach 
        k = len(nums) - k 
        def quickSelect(l, r): 
            pivot, p = nums[r], l
            for i in range(l, r): 
                if nums[i] <= pivot: 
                    nums[p], nums[i] = nums[i], nums[p]
                    p += 1
            nums[p], nums[r] = pivot, nums[p]
            if p > k: 
                return quickSelect(l, p -1)
            elif p < k: 
                return quickSelect(p + 1, r)
            else: 
                return nums[p]
        return quickSelect(0, len(nums) - 1)



