nums = list(map(int, input().split()))
order = input()

nums.sort()
result = []

for char in order:
    if char == 'A':
        result.append(str(nums[0]))
    elif char == 'B':
        result.append(str(nums[1]))
    elif char == 'C':
        result.append(str(nums[2]))
                
print(" ".join(result))