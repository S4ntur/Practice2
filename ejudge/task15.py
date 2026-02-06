a = int(input())
unique = set()

for i in range(a):
    name = input()
    unique.add(name)

print(len(unique))