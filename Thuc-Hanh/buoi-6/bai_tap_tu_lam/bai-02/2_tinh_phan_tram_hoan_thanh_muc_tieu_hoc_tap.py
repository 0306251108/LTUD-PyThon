phut_da_hoc = int(input())
muc_tieu = int(input())

tinh_phan_tram = lambda da_hoc, muc_tieu: min((da_hoc / muc_tieu) * 100, 100)

ket_qua = tinh_phan_tram(phut_da_hoc, muc_tieu)
print(f"{ket_qua:.2f}%")