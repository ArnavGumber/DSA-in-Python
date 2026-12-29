array = [3, 5, 7, 55, 25, 23, 9]
# Find maximum and minimum

def findMaxMin(arr):
    max = arr[0]
    min = arr[0]

    for elem in arr:
        if elem > max:
            max = elem
        if elem < min:
            min = elem
    return {
        'max': max,
        'min': min
    }

print(findMaxMin(array))

'''
Time Complexity: O(n)
Space Complexity: O(1)
'''