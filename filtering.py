import numpy as np

# Filtering = Refers to the process of selecting elemetens form an array that match a given condition

ages = np.array([
    [23, 45, 18, 52, 34, 29, 41, 56, 22, 37],
    [31, 12, 48, 27, 55, 19, 43, 25, 38, 50]
])

teenagers = ages[ages < 18]
adults = ages[(ages >= 18) & (ages < 50)]
seniors = ages[ages >= 50]
adultss = np.where(ages >= 18, ages, 0)

print(teenagers)
print(adults)
print(seniors)
print(adultss)