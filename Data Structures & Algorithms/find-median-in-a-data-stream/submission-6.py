import heapq

class MedianFinder:

    def __init__(self):
        self.minheap = []
        self.maxheap = []
        self.length = 0
        

    def addNum(self, num: int) -> None:
        if not self.maxheap:
            heapq.heappush(self.maxheap, -num)
            self.length += 1
            return
        
        if(len(self.maxheap) > len(self.minheap)):
            if(-self.maxheap[0] > num):
                maxheaptop = heapq.heappop(self.maxheap)
                heapq.heappush(self.minheap, -maxheaptop)
                heapq.heappush(self.maxheap, -num)           
            else:
                heapq.heappush(self.minheap,num)
        else:
            if(num > self.minheap[0]):
                minheaptop = heapq.heappop(self.minheap)
                heapq.heappush(self.maxheap, -minheaptop)
                heapq.heappush(self.minheap, num)
            else:
                heapq.heappush(self.maxheap, -num)

        self.length += 1

    def findMedian(self) -> float:
        if((self.length % 2) == 0):
            return (self.minheap[0] + -self.maxheap[0])/ 2
        
        return -self.maxheap[0]
        
        