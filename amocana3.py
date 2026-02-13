def chanacvleba(arr):
    max_marj = -1
    result = []
    
    for num in reversed(arr):
        result.append(max_marj)
        max_marj = max(max_marj, num)
    
    return result[::-1]


arr = [17,18,5,4,6,1]
print(chanacvleba(arr))  