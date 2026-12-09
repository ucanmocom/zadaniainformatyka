n = int(input())
x = n
y = n - 1
if n == 0:
    print("1")
else:
    while x > 1:
        n = n * y
        y = y - 1
        x = x - 1
    print(n)



 