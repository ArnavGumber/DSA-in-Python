array = [0, 0, 1, 1, 1, 1, 2, 2, 3, 5, 5, 5, 5, 6, 7, 7, 8]
target = 4

'''
Lower Bound is the index of the first element
that is greater than or equal to the target.

Lower Bound >= Target
Upper Bound > Target
'''

def lower_bound(arr: list, t: int):
    i_min = 0
    i_max = len(arr) - 1

    while True:
        i = (i_min+i_max)//2
        if arr[-1] < t:
            return -1

        if arr[i] < t:
            i_min = i+1
        elif arr[i] >= t:
            i_max = i
        if i_max-i_min <= 1:
            break

    return i_max

print(lower_bound(array, target))