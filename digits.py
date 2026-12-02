def digit_sum(n) :
    if n == 0:
        return n
    else:
        return n % 10 + digit_sum(n//10)
            

    
    