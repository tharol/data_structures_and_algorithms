
def largest_sum_of_subarray(nums):

    if not nums:
        return None
    current =best= nums[0]
    sub_arr = nums[:1]
    i,j = 0,0

    for index in range(1,len(nums)):
        if nums[index]+current >nums[index]:
            j = index
            current = nums[index]+current
        else:
            i =j = index
            current = nums[index]

        
        if current >best:
            best = current
            sub_arr = nums[i:j+1]
        
    

        

    return best,sub_arr
if __name__ == '__main__':

    arr = [-2,1,-3,4,-1,2,1,-5,4]

    print(largest_sum_of_subarray(arr))
    print(largest_sum_of_subarray([5,4,-1,7,8]))
    print(largest_sum_of_subarray([-3,-1,-2]))