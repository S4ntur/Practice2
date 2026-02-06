a = int(input())

for i in range(a):
    if 2**i == a:
        print("YES")
        exit()
print("NO")