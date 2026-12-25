def palindrome(n):

    temp = n
    rev = 0

    while n > 0:
        r = n % 10

        rev = rev * 10 + r
        n = n // 10

    if temp == rev:

        return True
    
    else:
        return False


num = int(input("Enter a number: "))

if palindrome(num):

  
     print("Palindrome")
else:
    print("Not Palindrome")