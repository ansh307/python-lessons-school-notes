print("enter the values of a, b and c quadratic equation ")
while True:
    a = int(input("a >>>"))
    b = int(input("b >>>"))
    c = int(input("c >>>"))
    d = b**2 - 4*a*c
    if d > 0:
        roots1= int(-b + (d)**1/2)
        roots2 = int(-b - (d) ** 1 / 2)
        print("root1 = ",roots1," root2 = ",roots2)
    elif d == 0:
        root = int(-b/(2 * a))
        print("root = ",root)
    else:
        print("no root")