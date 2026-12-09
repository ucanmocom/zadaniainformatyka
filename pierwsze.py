n = int(input())
if n > 0:
    if n % 3 == 0:
        while n > 0:
            
            print(n)
            n = n - 3
    elif n % 2 == 0:
        
            n = n - 2
            
            while n > 0:
                print(n)
                n = n - 3

    elif n % 3 == 1:
        n = n - 1

        while n > 0:
             print(n)
             n = n - 3


        
    
        




else:
    print("n nie jest liczba wieksza od 0")
