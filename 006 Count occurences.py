array = [1, 2, 3, 5, 6, 6, 3, 8, 8, 44, 3, 22, 54]
target = 2

def countOccurences(arr, t):
    occurences = 0
    for item in arr:
        if item == t:
            occurences += 1
    return occurences

print(countOccurences(array, target))

'''
Time Complexity: O(n)
Auxiliary Space: O(1)
'''