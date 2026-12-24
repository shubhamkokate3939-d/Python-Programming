def Div(A):
    if A % 3 == 0 and A % 5 == 0:
        print("number is divisible by 3 and 5")

    else:
        print("Number is not divisible by 3 and 5")

No = int(input("Enter number :"))

Div(No)