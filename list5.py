import statistics as miangin

num = []

total = 0

for i in range(5) :
    vared = int(input(f"adad {i + 1} ra vared konid"))
    num.append(vared)
print(num)

for j in num :
    total += j
print(total)

print(miangin.mean(num))