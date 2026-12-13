try:
    tuoi = int(input("Nhập tuổi: "))
except ValueError:
    print("Cần nhập số nguyên")
else:
    if tuoi < 0:
        print("Tuổi không hợp lệ")
    else:
        if tuoi < 17:
            print("Chưa trưởng thành")
        else:
            print ("Đã trưởng thành")