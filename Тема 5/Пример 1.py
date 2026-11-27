maxr = 0
for n in range(1, 13):
    b = bin(n)[2:]
    if n % 2 == 0:
        b = "10" + b
    else :
        b = "1" + b + "01"

    R = int(b, 2)
    maxr = max(maxr, R)
print(maxr)