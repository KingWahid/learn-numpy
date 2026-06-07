import numpy as np


array = np.array([
    [['A', 'B', 'C'], ['D', 'E', 'F'], ['G', 'H', 'I']],
    [['J', 'K', 'L'], ['M', 'N', 'O'], ['P', 'Q', 'R']],
    [['S', 'T', 'U'], ['V', 'W', 'X'], ['Y', 'Z', '!']]
])

word = array[2, 1, 1] + array[0, 0, 0] + array[0, 2, 1]

print(array.ndim)
print(array.shape)
print(array[0, 0, 0])
print(word)
