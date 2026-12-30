class Solution:
    def mostBooked(self, n: int, meetings: List[List[int]]) -> int:
        meetings.sort()
        # 2 min-heap, one for available rooms (available_time, room_number), one for room number
        busy_heap = [] # (free_time, room_number)
        free_heap = list(range(n)) # (room_number)
        counter = [0] * n
        for start, end in meetings:
            duration = end - start
            while busy_heap and start >= busy_heap[0][0]:
                _, room = heapq.heappop(busy_heap)
                heapq.heappush(free_heap, room)
            
            if free_heap:
                room = heapq.heappop(free_heap)
                heapq.heappush(busy_heap, (end, room))
            else:
                free_time, room = heapq.heappop(busy_heap)
                heapq.heappush(busy_heap, (free_time + duration, room))
            counter[room] += 1
        

        return counter.index(max(counter))


