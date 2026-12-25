def check(c):
    if c in 'aeiouAEIOU':
        print("Vowel")
    else:
        print("Consonant")


c = input("Enter a character: ")
check(c)