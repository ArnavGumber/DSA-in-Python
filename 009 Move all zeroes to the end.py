array = [3, 6, 0, 5, 0, 0, 5, 3, 3, 2, 1]
# Shift the zeroes towards the end

def shiftZeroes(arr):
    position = 0

    for elem in arr:
        if elem != 0:
            arr[position] = elem
            position += 1
        
    while position < len(arr):
        arr[position] = 0
        position += 1
    return arr
    

print(shiftZeroes(array))

'''
Time Complexity: O(n)
Auxiliary Space: O(n)
'''