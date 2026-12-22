import heapq
class MedianFinder:

    def __init__(self):
        self.l = []
        self.r = []

    def addNum(self, num: int) -> None:
        if len(self.l) > len(self.r):
            heapq.heappush(self.r, num)
        else:
            heapq.heappush(self.l, -num)
        
        if self.l and self.r and -self.l[0] > self.r[0]:
            v1 = heapq.heappop(self.l)
            v2 = heapq.heappop(self.r)
            heapq.heappush(self.l, -v2)
            heapq.heappush(self.r, -v1)



    def findMedian(self) -> float:
        # print(self.l, self.r)
        if (len(self.l) > len(self.r)) % 2 == 1:
            return -self.l[0]
        else:
            return round((-self.l[0] + self.r[0]) / 2, 1)

        
        