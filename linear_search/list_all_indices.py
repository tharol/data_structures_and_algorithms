
def list_all_indices(arr,target):
    result = []
    for index,num in enumerate(arr):
        if num == target:
            result.append(index)
    return result

if __name__ == '__main__':
    arr = [1,2,3,4,5,1,3,1,6]
    target  = 1
    result = list_all_indices(arr,target)
    print(result)