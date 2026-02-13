def sort_by_parity(nums):
    evens = [num for num in nums if num % 2 == 0]
    odds = [num for num in nums if num % 2 != 0]
    return evens + odds

nums = [3,1,2,4]
print(sort_by_parity(nums))  
