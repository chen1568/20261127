#D1546627_陳睿澤
from cups import build_cups
from report import make_report

name = input().split(" ")
n = int(input())
giver = []
count = []
for i in range(n):
    temp = input().split(" ")
    giver.append(temp[0])
    count.append(int(temp[1]))
lsit = build_cups(name,giver,count)
ans = make_report(lsit)
for i in range(len(ans)):
    print(ans[i])
