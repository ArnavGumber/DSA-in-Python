array = [1, 3, 3, 3, 6, 7, 8, 8, 9, 12, 45]
# Remove duplicate elements from this array

def removeDuplicates(arr):
    lastItem = arr[0]
    newArray = [arr[0]]
    i = 1
    while i < len(arr):
        if arr[i] != lastItem:
            newArray.append(arr[i])
        lastItem = arr[i]
        i += 1
    return newArray

print(removeDuplicates(array))

'''
Time Complexity: O(n)
Auxiliary Space: O(n)
'''