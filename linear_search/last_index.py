
def get_last_index(arr,target):
    result = -1
    for index,num in enumerate(arr):
        if num == target:
            result = index
    return result

if __name__ == '__main__':
    arr = [1,2,3,4,5,1,3,1,6]
    target  = 99
    result = get_last_index(arr,target)
    print(result)