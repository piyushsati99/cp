import random
from bisect import bisect_left,bisect_right

class MajorityChecker:

    def __init__(self, arr: list[int]):
        self.arr = arr
        self.a = [(arr[i],i) for i in range(len(arr))]
        self.a.sort()

    def query(self, l: int, r: int, threshold: int) -> int:
        for i in range(30):
            pos = random.randint(l, r)
            val = self.arr[pos]
            count = bisect_right(self.a,(val,r))-bisect_left(self.a,(val,l))
            if count>=threshold:
                return val
        return -1




# Your MajorityChecker object will be instantiated and called as such:
# obj = MajorityChecker(arr)
# param_1 = obj.query(left,right,threshold)
