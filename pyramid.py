#D1546627_陳睿澤
def cups_needed(h):
    if(h==0):
        return 0
    return cups_needed(h-1)+h


