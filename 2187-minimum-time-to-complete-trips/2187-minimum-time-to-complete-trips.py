class Solution:
    def minimumTime(self, arr: list[int], totalTrips: int) -> int:
        left, right = min(arr),min(arr)*totalTrips
        def check(n):
            time = 0
            for x in arr:
                time += mid // x
            return time >= totalTrips
        while left<=right:
            mid = (left + right)//2
            if check(mid):
                right = mid-1
            else:
                left = mid+1
        return left
