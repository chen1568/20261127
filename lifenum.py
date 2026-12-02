from digits import digit_sum

def life_number(n):
    if n <10:
        return n
    else: 
        return life_number(digit_sum(n))
        