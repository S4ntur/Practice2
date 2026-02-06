a = int(input())
nums = input().split()

mx = int(nums[0])
index = 0
for num in nums:
    if mx < int(num):
        mx = int(num)

for i in range(a):
    if nums[i] == str(mx):
        index = i
print(index + 1)