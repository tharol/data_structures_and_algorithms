
def largest_sum_of_subarray(nums):
    
    if nums is None:
        return None

    current= best=nums[0]

    for num in nums[1:]:
       current = max(num,current+num)
       best = max(best,current)
        
    return best


if __name__ == '__main__':

    arr = [-2,1,-3,4,-1,2,1,-5,4]

    print(largest_sum_of_subarray(arr))
    print(largest_sum_of_subarray([5,4,-1,7,8]))
    print(largest_sum_of_subarray([-3,-1,-2]))