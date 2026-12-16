def phan_tich_lo_hang(tong_sp, so_loi):
    so_dat = tong_sp - so_loi
    ty_le_loi = (so_loi / tong_sp) * 100
    dat_yeu_cau = ty_le_loi <= 5
    return so_dat, ty_le_loi, dat_yeu_cau

tong = int(input())
loi = int(input())

sp_dat, ty_le, ket_qua = phan_tich_lo_hang(tong, loi)

print(sp_dat)
print(f"{ty_le:.2f}%")
if ket_qua:
    print("Đạt yêu cầu")
else:
    print("Không đạt yêu cầu")