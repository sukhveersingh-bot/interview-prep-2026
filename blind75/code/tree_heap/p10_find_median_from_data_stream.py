"""LeetCode 295 — Find Median from Data Stream."""
import heapq


class MedianFinder:
    def __init__(self):
        self.small: list[int] = []  # max-heap via negation
        self.large: list[int] = []  # min-heap

    def addNum(self, num: int) -> None:
        heapq.heappush(self.small, -num)
        heapq.heappush(self.large, -heapq.heappop(self.small))
        if len(self.large) > len(self.small):
            heapq.heappush(self.small, -heapq.heappop(self.large))

    def findMedian(self) -> float:
        if len(self.small) > len(self.large):
            return float(-self.small[0])
        return (-self.small[0] + self.large[0]) / 2.0


if __name__ == "__main__":
    mf = MedianFinder()
    mf.addNum(1)
    mf.addNum(2)
    assert mf.findMedian() == 1.5
    mf.addNum(3)
    assert mf.findMedian() == 2.0
    mf2 = MedianFinder()
    mf2.addNum(5)
    assert mf2.findMedian() == 5.0
    mf2.addNum(1)
    assert mf2.findMedian() == 3.0
    print("p10_find_median_from_data_stream.py: all tests passed")
