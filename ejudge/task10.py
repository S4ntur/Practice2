a = int(input())
arr = []
nums = input().split()
for i in range(a):
    arr.append(int(nums[i]))
arr.sort(reverse=True)
for num in arr:
    print(num, end=' ')