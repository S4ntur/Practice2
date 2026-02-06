a = int(input())
doramas = {}

for i in range(a):
    watched = input().split()
    if watched[0] in doramas:
        doramas[watched[0]] += int(watched[1])
    else:
        doramas[watched[0]] = int(watched[1])

res = list(doramas.keys())
res.sort()
for x in res:
    print(x, doramas[x])