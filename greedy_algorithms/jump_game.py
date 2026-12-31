
def can_jump(nums):
    farthest = 0

    for index,jumps in enumerate(nums):
        if index>farthest:
            return False
        farthest = max(farthest,index+jumps)

    return True
if __name__ =='__main__':

    nums = [2,3,1,1,4]
    print(can_jump([2, 3, 1, 1, 4]))   # True
    print(can_jump([3, 2, 1, 0, 4]))   # False
    print(can_jump([0]))               # True
    print(can_jump([2, 0, 0]))  