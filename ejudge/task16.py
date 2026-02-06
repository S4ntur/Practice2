a = int(input())
nums = input().split()
arr = []
check = set()

for i in range(a):
    arr.append(int(nums[i]))

for num in nums:
    if num not in check:
        print("YES")
        check.add(num)
    else:
        print("NO")