nums = [12, 7, 9, 20, 15]
print("Sum:", sum(nums))
print("Even:", [n for n in nums if n % 2 == 0])
for n in nums:
    print(n, "pass" if n >= 10 else "fail")
