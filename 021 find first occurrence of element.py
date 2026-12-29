array = [1, 2, 2, 2, 4, 5, 6, 6, 6, 7, 8, 9, 9, 10]
target = 20
# Find first occurance of {target} in this array

def search(arr: list, t):
    i_min = 0
    i_max = len(arr)-1

    while i_min < i_max:
        i = (i_min+i_max)//2

        if arr[i] == t:
            i_max = i
        elif arr[i] > t:
            i_max = i-1
        elif arr[i] < t:
            i_min = i+1
    if arr[i_min] == t:
        return i_min
    else:
        return

print(search(array, target))
