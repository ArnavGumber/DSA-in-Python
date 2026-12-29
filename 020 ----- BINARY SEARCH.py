'''
Binary Search is significantly faster than Linear Search.

But there is one mandatory condition:
Array must be sorted
Binary Search repeatedly divides the search range into two halves.
'''

array = [1, 3, 5, 7, 10, 33, 38, 40, 41, 78, 94, 100, 126]
target = 40

def binary_search(arr, t):
    i_min = 0
    i_max = len(arr)-1

    while i_min < i_max:
        if (i_max + i_min)% 2 == 0: # Odd
            i = int((i_max+i_min)/2)
        elif (i_max + i_min)%2 != 0: # Even
            i = int((i_max+i_min-1)/2)

        if t == arr[i]:
            return i
        elif t > arr[i]:
            i_min = i+1
        elif t < arr[i]:
            i_max = i-1

print(binary_search(array, target))