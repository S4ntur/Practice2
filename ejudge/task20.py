a = int(input())

cmd = {}

for i in range(a):
    x = input().split()
    if x[0] == "set":
        cmd[x[1]] = x[2]
    else:
        if x[1] not in cmd:
            print("KE: no key ", x[1], "found in the document")
        else:
            print(cmd.get(x[1]))