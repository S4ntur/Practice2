a = int(input())

nums = {}

for i in range(a):
    num = input()
    if num in nums:
        nums[num] += 1
    else:
        nums[num] = 1
res = 0
for num in nums:
    if nums[num] == 3:
        res += 1
print(res)