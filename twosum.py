nums = list(map(int, input("Enter numbers: ").split()))
target = int(input("Enter target: "))
seen = {}
for i, num in enumerate(nums):
    diff = target - num
    if diff in seen:
        print([seen[diff], i])
        break
    seen[num] = i
