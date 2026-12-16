import random
def may_chon():
    return random.choice(["keo", "bua", "bao"])

def xac_dinh_ket_qua(nguoi, may):
    if nguoi == may:
        return "Hòa"
    elif (nguoi == "keo" and may == "bao") or \
         (nguoi == "bao" and may == "bua") or \
         (nguoi == "bua" and may == "keo"):
        return "Thắng"
    else:
        return "Thua"

nguoi_choi = input()
if nguoi_choi not in ["keo", "bua", "bao"]:
    print("Không hợp lệ")
else:
    lua_chon_may = may_chon()
    print(f"Máy chọn: {lua_chon_may}")
    print(xac_dinh_ket_qua(nguoi_choi, lua_chon_may))