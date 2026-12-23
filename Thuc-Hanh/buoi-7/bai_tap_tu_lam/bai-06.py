muc_tieu = int(input("Nhap muc tieu: "))
gui_hang_thang = int(input("Nhaptien gui hang thang: "))

thang = 0
so_tien = 0

while so_tien < muc_tieu:
  so_tien += gui_hang_thang
  thang += 1

print(thang)
print(so_tien)