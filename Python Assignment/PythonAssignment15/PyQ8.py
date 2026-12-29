numbers = [10, 15, 20, 30, 45, 50, 60]

result = list(filter(lambda x: x % 3 == 0 and x % 5 == 0, numbers))

print(result)