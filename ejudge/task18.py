a = int(input())
arr = []
for i in range(a):
    arr.append(input())

check = {}
for i in range(a):
    if arr[i] not in check:
        check[arr[i]] = i+1

srtd = list(check.keys())
srtd.sort()

for x in srtd:
    print(x, check[x])