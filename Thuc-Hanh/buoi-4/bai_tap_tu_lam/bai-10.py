try:
    tuoi = int(input())
except ValueError:
    print("Cần nhập số nguyên")
else:
    if tuoi < 0:
        print("Tuổi không hợp lệ")
    else:
        print(f"Chào bạn, bạn {tuoi} tuổi!")
