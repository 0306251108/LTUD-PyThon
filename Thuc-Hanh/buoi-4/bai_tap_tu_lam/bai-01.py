try:
    n = int(input())
except ValueError:
    print("Cần nhập số nguyên")
else:
    if n % 2 == 0:
        print("Số chẵn")
    else:
        print("Số lẻ")