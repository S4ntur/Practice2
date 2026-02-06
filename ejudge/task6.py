a = int(input())
nums = input().split()

mx = int(nums[0])
for num in nums:
    if mx < int(num):
        mx = int(num)
print(mx)