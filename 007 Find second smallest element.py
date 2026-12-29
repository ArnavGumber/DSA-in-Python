array = [2, 3, 4, 5]

def findSecondSmallestElement(arr):
    smallest = min(arr[0], arr[1])
    secondSmallest = max(arr[0], arr[1])

    i = 1
    while i < len(arr):
        elem = arr[i]
        if elem < smallest:
            secondSmallest = smallest
            smallest = elem
        elif (elem > smallest and elem < secondSmallest) or (smallest == secondSmallest and elem > smallest):
            secondSmallest = elem
        i += 1
    return secondSmallest

print(findSecondSmallestElement(array))

'''
Time Complexity: O(n)
Auxiliary Space: O(1)
'''