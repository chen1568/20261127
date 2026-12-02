#D1546627_陳睿澤
from pyramid import cups_needed

def max_height(cups,h):
    if(cups_needed(h)>cups):
        return h-1
    else:
        return max_height(cups,h+1)

