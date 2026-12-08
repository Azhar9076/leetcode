class Solution:
    def distanceBetweenBusStops(self, distance: List[int], start: int, destination: int) -> int:
        total = sum(distance)
        if start > destination:
            start, destination = destination , start
        direct = sum(distance[start:destination])
        other = total - direct
        return min(direct, other)    