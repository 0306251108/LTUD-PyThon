so_vo = int(input("Nhập số quyển vở: "))
suc_chua = int(input("Nhập sức chứa mỗi thùng: "))

so_thung_day = so_vo // suc_chua
so_vo_le = so_vo % suc_chua
can_them_thung = so_vo_le > 0

print("Số thùng đầy:", so_thung_day)
print("Số vở lẻ:", so_vo_le)
print("Cần thêm thùng:", can_them_thung)
