def power2(number):
    if (number == 0):
        return 0
    elif ((number & (~(number - 1))) == number):
        return 1
    else:
        return 0
    






number = int(input("Enter a number: "))
if (power2(number)):
    print(number, "is a power of 2.")
else:
    print(number, "is not a power of 2.")