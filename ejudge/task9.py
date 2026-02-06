a = int(input())
nums = input().split()

mx = int(nums[0])
mn = int(nums[0])
for num in nums:
    if mx < int(num):
        mx = int(num)
    if mn > int(num):
        mn = int(num)

for num in nums:
    if num == str(mx):
        print(mn, end=' ')
    else:
        print(num, end=' ')