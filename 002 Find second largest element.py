array = [4, 2, 34, 55, 23]
# Find second largest element of this array

def sle(arr):
    if len(arr) <= 1:
        return False
    largest = max([arr[0], arr[1]])
    secondLargest = min([arr[0], arr[1]])

    for item in arr:
        if item > largest:
            secondLargest = largest
            largest = item
        elif item < largest and item > secondLargest:
            secondLargest = item

    return {
        'Second Largest Element': secondLargest
    }

print(sle(array))

'''
Time: O(n)
Space: O(1)
'''