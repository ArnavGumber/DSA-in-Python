array = [3, 3, 6, 8, 11]
# Check if elents of this array are in ascending order

def isSorted(arr):
    lastElem = arr[0]
    sorted = True
    for item in arr:
        if item < lastElem:
            sorted = False
            break
        lastElem = item
    return sorted

print(isSorted(array))

'''
Time Complexity: O(n)
Auxiliary Space: O(1)
'''