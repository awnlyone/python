#!/usr/bin/env python3

nums = [2,8,9,48,8,22,-12,2]
print(nums)

numsGreaterThan5 = []
for num in nums:
    if num > 5:
        numsGreaterThan5.append(num + 2)
        
unset = set(numsGreaterThan5)
print(unset)