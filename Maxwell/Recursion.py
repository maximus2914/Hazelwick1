def power(base, exponent):
    if exponent == 0:
        return 1
    else:
        return base * power(base, exponent-1)

while True:
    num = int(input("Enter a base: "))
    exp = int(input("Enter an exponent: "))
    print()
    print(power(num, exp))
    print()