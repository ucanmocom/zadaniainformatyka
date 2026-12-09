n = int(input())
x = 0

if n % 2 == 0:
    n = n - 1
    while n > 0:
        
        x = x + n
        n = n - 2


elif n % 2 == 1:
    while n > 0:
        x = x + n
        n = n - 2


else:
    print("zle n")


print(x)
