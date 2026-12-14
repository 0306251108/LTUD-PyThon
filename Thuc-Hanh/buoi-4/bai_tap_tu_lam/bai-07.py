la_thanh_vien = input ("la thanh vien hay khong: ")
da_tra_phi = input ("da tra phi hay chua: ")
la_quan_tri_vien = input ("la quan tri vien hay khong: ")
pham_vi_gia_tri =["true", "false"]
if not (
la_thanh_vien in pham_vi_gia_tri and da_tra_phi in pham_vi_gia_tri and la_quan_tri_vien in pham_vi_gia_tri
):
    print("Cần nhập true hoặc false")
else:
    if (la_thanh_vien == "true" and da_tra_phi == "true") or la_quan_tri_vien == "true":
        print("Được phép truy cập")
    else:
        print("Không được phép truy cập")