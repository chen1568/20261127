#D1546627_陳睿澤
from pyramid import cups_needed
from height import max_height

def make_report(cups):
    lines = []
    for name,num in cups.items():
        h = max_height(num,1)
        if(h<=0):
            lines.append(f'{name}：杯子不夠疊一層')
        else:
            r = num - cups_needed(h)
            lines.append(f'{name}：疊{h}層，剩{r}個')
    return lines
