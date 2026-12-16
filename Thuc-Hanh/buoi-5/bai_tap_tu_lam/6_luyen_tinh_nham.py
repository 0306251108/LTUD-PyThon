import random
def tao_cau_hoi(can_duoi=1, can_tren=20):
    a = random.randint(can_duoi, can_tren)
    b = random.randint(can_duoi, can_tren)
    return a, b, a + b

def cham_cau_tra_loi(tra_loi, dap_an, diem_dung=10):
    if tra_loi == dap_an:
        return diem_dung
    return 0

so_1, so_2, tong = tao_cau_hoi()
print(f"Tính: {so_1} + {so_2} = ?")

nguoi_tra_loi = int(input())
diem = cham_cau_tra_loi(nguoi_tra_loi, tong)

if diem > 0:
    print("Chính xác")
else:
    print(f"Chưa đúng. Đáp án là {tong}")

print(f"Điểm: {diem}")
