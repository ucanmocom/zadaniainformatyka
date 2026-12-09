n = int(input())
i = 0
d = 0 
z = 0
u = 0

while n > 0:
    i = int(input())
    if i > 0:
        d = d + 1
    elif i == 0:
        z = z + 1
    elif i < 0:
        u = u + 1
    n = n - 1

print(d)
print(z)
print(u)


    
