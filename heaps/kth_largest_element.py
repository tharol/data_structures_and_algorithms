import heapq

def kth_largest_element(arr,k):

    if not arr or k < 1 or k > len(arr):
    
        return None
    
    #create max heap

    max_heap = [-x for x in arr]

    heapq.heapify(max_heap)

    for i in range(k):
        top = heapq.heappop(max_heap)

    return -top

if __name__ == '__main__':

    arr = [3,2,1,5,6,4]
    result = kth_largest_element(arr,3)
    print(result)
