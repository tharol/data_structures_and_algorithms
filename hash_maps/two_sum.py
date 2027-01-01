
def two_sum(nums,target):

    seen = {}

    for i , num in enumerate(nums):

        need = target-num

        if need in seen:
            return [seen[need],i]      
        seen[num] = i



    return None

if __name__ =='__main__':
    nums = [2,7,11,15]
    target = 9
    print(two_sum(nums,target))

    # nums = [3,2,4]
    # target = 6 
    # print(two_sum(nums,target))

    # nums = [3,3]
    # target = 6 
    # print(two_sum(nums,target)) 

    # print(two_sum([1, 5, 3], 4)) 