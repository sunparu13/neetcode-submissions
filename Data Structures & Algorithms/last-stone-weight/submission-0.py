class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stones=[-stone for stone in stones]
        stones_heap = heapq.heapify(stones)

        while len(stones)>1:
            max_s = heapq.heappop(stones)
            sec_s = heapq.heappop(stones)
            if -max_s > -sec_s:
                heapq.heappush(stones, max_s-sec_s)
        stones.append(0)

        return abs(stones[0])


        