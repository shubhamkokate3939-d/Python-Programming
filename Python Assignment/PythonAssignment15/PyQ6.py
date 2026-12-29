from functools import reduce

numbers = [10, 20, 5, 40, 30]

result = reduce(lambda x, y: x if x < y else y, numbers)

print(result)