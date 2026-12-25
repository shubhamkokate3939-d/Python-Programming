def binary(n):
    b = ""

    while n > 0:
        r = n % 2
        b = str(r) + b
        n = n // 2

    print("Binary Equivalent:", b)


num = int(input("Enter a number: "))
binary(num)