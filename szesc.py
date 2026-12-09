n = int(input())
y = 0
h = 0
#h = najwiksza liczba 

while n > 0:
    y = int(input())
    if y > h:
        h = y
    n = n - 1 



print(h)