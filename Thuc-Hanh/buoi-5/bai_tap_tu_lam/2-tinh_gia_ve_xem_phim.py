def tinh_gia_ve(tuoi, gia_goc=80000):
    if tuoi < 12:
        return int(gia_goc * 0.5)
    elif tuoi >= 60:
        return int(gia_goc * 0.7)
    else:
        return int(gia_goc)

tuoi_nhap = int(input())
gia_goc_moi = int(input())

print(tinh_gia_ve(tuoi_nhap))

print(tinh_gia_ve(gia_goc=gia_goc_moi, tuoi=tuoi_nhap))