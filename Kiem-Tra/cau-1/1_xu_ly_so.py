try:
    print("nhap so nguyen duong n co 3 chu so:")
    n = int(input())
    if n >= 100 and n <= 999:
        tram = n // 100
        chuc = (n // 10) % 10
        don_vi = n % 10
        so_dao_nguoc = don_vi * 100 + chuc *10 + tram 
        tong_chu_so = tram + chuc + don_vi
        doi_xung = n == so_dao_nguoc
        armstrong = (n == tram **3 + chuc ** 3 + don_vi ** 3)
        print(so_dao_nguoc)
        print(tong_chu_so)
        print(doi_xung)
        print(armstrong)
    else:
        print ("du lieu khong hop le!!!")
except ValueError:
    print("du lieu khong hop le!!")