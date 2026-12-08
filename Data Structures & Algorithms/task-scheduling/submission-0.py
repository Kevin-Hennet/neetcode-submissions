class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count = {}
        for task in tasks: 
            count[task] = count.get(task, 0) + 1
        maxHeap = [cnt for cnt in count.values()]
        heapq.heapify_max(maxHeap)
        time = 0 
        q = deque()
        while maxHeap or q: 
            time += 1
            if maxHeap: 
                curr = heapq.heappop_max(maxHeap) - 1
                if curr: 
                    q.append([curr, time + n])
            if q and q[0][1] == time: 
                heapq.heappush_max(maxHeap, q.popleft()[0])

        return time 