array = [1, 2, 3, 4, 5, 6, 7]
# Reverse this array using two pointers approach

'''
Algorithm
1. Create the left pointer at the beginning.
2. Create the right pointer at the end.
3. Swap the elements at both pointers.
4. Move left one position forward.
5. Move right one position backward.
6. Repeat until left is no longer smaller than right.
'''

i = 0

while i < len(array)/2:
    array[i], array[len(array)-1 - i] = array[len(array)-1 - i], array[i]
    i += 1

print(array)

'''
Time Complexity: O(n/2) = O(n)
Auxiliary Space: O(1)
'''