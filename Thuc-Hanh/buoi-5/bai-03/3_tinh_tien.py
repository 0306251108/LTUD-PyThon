def tinh_tien(so_luong, don_gia=10000):
    return so_luong * don_gia

print(tinh_tien(2))
print(tinh_tien(2, 12000))
print(tinh_tien(don_gia=12000, so_luong=3))

def tinh_tien(so_luong, don_gia=10000):
    return so_luong * don_gia

so_luong = int(input())
don_gia = int(input())
tien_hang = tinh_tien(so_luong, don_gia)
print(tien_hang)

def tinh_tien(so_luong, don_gia=10000):
    return so_luong * don_gia

def them_phi(tien_hang, phi):
    return tien_hang + phi

tien_hang = tinh_tien(3, 12000)
tong_tien = them_phi(tien_hang, 15000)
print(tien_hang)
print(tong_tien)