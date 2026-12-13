try:
    a = float(input())
    b = float(input())
    c = float(input())
except ValueError:
    print("Cần nhập số")
else:
    if not (a > 0 and b > 0 and c > 0 and (a + b > c) and (a + c > b) and (b + c > a)):
        print("Không hợp lệ")
    else:
        x, y, z = sorted([a, b, c])
        is_vuong = abs(x**2 + y**2 - z**2) < 0.0001
        is_can = (a == b) or (b == c) or (a == c)
        if a == b == c:
            print("Đều")
        elif is_vuong and is_can:
            print("Vuông cân")
        elif is_vuong:
            print("Vuông")
        elif is_can:
            print("Cân")
        else:
            print("Thường")
