n = int(input())
x = n
print(x)


if n % 3 == 0 :
    while n > 0:
        while n % 5 == 0:
                    n = n - 3
        print(n)
        n = n - 3
    
elif x % 5 == 0 :
    while x > 0:
       
       
        while x % 3 == 0:
            x = x - 5
        
        print(x)
        
        x = x - 5

else:
    print("nie ma takich dzielnikow")


#cos nie wyszlo