array = [1, 2, 3, 4, 5]
# Rotate this array one position to the right

def rotate(arr: list):
    i = len(arr)-1
    last_elem = arr[-1]
    while i > 0:
        arr[i] = arr[i-1]
        i -= 1
    arr[0] = last_elem
    return arr

print(rotate(array))

'''
Time Complexity: O(n)
Space Complexity: O(1)
'''