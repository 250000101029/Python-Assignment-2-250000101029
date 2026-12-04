lo = int(input("Start: "))
hi = int(input("End: "))
for n in range(max(lo, 2), hi + 1):
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            break
    else:
        print(n, end=" ")
print()
