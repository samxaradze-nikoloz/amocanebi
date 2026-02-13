def waige(nums):
    araa0 = [num for num in nums if num != 0]
    zeros = [0] * (len(nums) - len(araa0))
    return araa0 + zeros

nums = [0,1,0,3,12]
print(waige(nums))  
