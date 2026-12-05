class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        """
         my approach 
        distances = []
        res = [] 
        for point in points: 
            distance = ((((point[0] - 0) ** 2) + ((point[1] - 0)** 2))** (1/2))
            distances.append(distance)
        minHeap = distances
        heapq.heapify(minHeap)
        for i in range(k):
            index = distances.index(heapq.heappop(minHeap))
            res.append(points[index])
        return res
        """
        # after conceptual
        res = []
        for point in points: 
            distance = ((point[0]) ** 2) + (point[1] ** 2) 
            point.insert(0, distance)
        minHeap = points
        heapq.heapify(minHeap)
        for i in range(k):
            closest = heapq.heappop(minHeap)
            res.append([closest[1], closest[2]])
        return res
        
        
        