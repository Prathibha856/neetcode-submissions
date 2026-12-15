import heapq

class MedianFinder:
    def __init__(self):
        self.small = []   # max-heap (store negated values) — lower half
        self.large = []   # min-heap — upper half

    def addNum(self, num: int) -> None:
        # Push onto the appropriate heap
        if not self.small or num <= -self.small[0]:
            heapq.heappush(self.small, -num)
        else:
            heapq.heappush(self.large, num)

        # Rebalance: ensure len(small) is len(large) or len(large) + 1
        if len(self.small) > len(self.large) + 1:
            heapq.heappush(self.large, -heapq.heappop(self.small))
        elif len(self.large) > len(self.small):
            heapq.heappush(self.small, -heapq.heappop(self.large))

    def findMedian(self) -> float:
        if len(self.small) == len(self.large):
            return (-self.small[0] + self.large[0]) / 2
        else:
            return -self.small[0]