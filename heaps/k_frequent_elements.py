import heapq

def k_frequent_elements(arr,k):

    if arr is None or k<0 or k>len(arr):
        return None

    counter = {}
    frequency_heap = []

    for i in arr:
        if i in counter:
            counter[i]=counter[i]+1
        else:
            counter[i] = 1

    for num,counts in counter.items():
        heapq.heappush(frequency_heap,(counts,num))
        
        if len(frequency_heap)>k:
            heapq.heappop(frequency_heap)
        
    k_frequent_elements = []

    for i in range(k):
        count,elem = heapq.heappop(frequency_heap)
        k_frequent_elements.append(elem)
    return k_frequent_elements

        

    






if __name__ == '__main__':

    arr = [1,1,1,2,2,2,3,3,4,5,6,6,7,7,7,7]

    k = 2

    res = k_frequent_elements(arr,k)

    print(res)