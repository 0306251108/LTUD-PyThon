a = int(input("Nhap a: "))
b = int(input("Nhap b: "))

boi = max(a, b)
while boi % a != 0 or boi % b != 0:
  boi += 1

print(boi)