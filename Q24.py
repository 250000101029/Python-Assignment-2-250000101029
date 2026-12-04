a = float(input("a: "))
b = float(input("b: "))
c = float(input("c: "))
if a >= b and a >= c:
    print("Greatest =", a)
elif b >= c:
    print("Greatest =", b)
else:
    print("Greatest =", c)
