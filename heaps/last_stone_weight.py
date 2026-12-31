
import heapq

def last_stone_weight(arr):

    arr_heap = []
    for i in arr:
        heapq.heappush(arr_heap,-i)
    
    while arr_heap:
        if len(arr_heap)>=2:
            first = heapq.heappop(arr_heap)
            second = heapq.heappop(arr_heap)

            if first != second:
                diff = -first - (-second)
                heapq.heappush(arr_heap,-diff)
        else:
            return -arr_heap[0] if arr_heap else 0
    return -arr_heap[0] if arr_heap else 0
    

if __name__ == '__main__':

    arr = [1,1]
    weight = last_stone_weight(arr)
    print(weight)