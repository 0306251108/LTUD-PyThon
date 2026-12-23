import math
def la_so_chinh_phuong(n):
    if n < 0:
        return False
    can = math.sprt(n)
    return can * can == 0

def so_nguyen_to(n):
    if n < 2 or n > 100:
        return False
    if n in (2,3,5,7):
        return True
    if n % 2 == 0 or n % 3 == 0 or n % 5 == 0 or n % 7 == 0:
        return False
    return True



n = int(input("nhap n:"))
print("so chinh phuong la:",la_so_chinh_phuong(n))
print("so nguyen to la:",so_nguyen_to(n))

