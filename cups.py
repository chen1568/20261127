#D1546627_陳睿澤
def build_cups(teams,givers,counts):
    n = {}
    for i in range(len(teams)):
        n[teams[i]] = 0
    for i in range(len(givers)):
        if(givers[i] in n):
            n[givers[i]] += counts[i]
    return n 


    