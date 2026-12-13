n = int(input())
t = n

while  t > 0:

    if t % 3 == 0 and t % 5 != 0:
        print(t)


    
    t = t - 3

while n > 0:

    if n % 5 == 0 and n % 3 != 0:
        print(n)

    n = n - 1
    
