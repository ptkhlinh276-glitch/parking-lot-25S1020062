PHI_MOI_GIO = 3000
SUC_CHUA = 3 
GIA_CO_BAN = {"xe_may": 3000, "o_to": 20000} 
 
bai_xe = []  # mỗi xe: {"bien_so": ..., "loai": ..., "gio_vao": ...} 
 
 
def gui_xe(bien_so, loai, gio_vao):
    if len(bai_xe) >= SUC_CHUA:
        return False
    if loai not in GIA_CO_BAN:
        return False
    for xe in bai_xe:
        if xe["bien_so"] == bien_so:
            return False
    bai_xe.append({"bien_so": bien_so, "loai": loai, "gio_vao": gio_vao})
    return True 
 
 
def xem_bai_xe():
    for xe in bai_xe:
        print(
            f"- Biển số: {xe['bien_so']} | Loại: {xe['loai']} | Giờ vào: {xe['gio_vao']}h"
        )
    return SUC_CHUA - len(bai_xe) 
 
 
def lay_xe(bien_so, gio_ra):
    for i, xe in enumerate(bai_xe):
        if xe["bien_so"] == bien_so:
            if gio_ra < xe["gio_vao"]:
                return -1
            so_gio = gio_ra - xe["gio_vao"]
            gio_them = so_gio - 2 if so_gio > 2 else 0
            phi = GIA_CO_BAN[xe["loai"]] + gio_them * PHI_MOI_GIO
            bai_xe.pop(i)
            return phi
    return -1
 
if __name__ == "__main__":
    print("Quản lý nhà gửi xe")
    gui_xe("75F1-12345", "xe_may", 8)
    gui_xe("75A-67890", "o_to", 9)
    cho_trong = xem_bai_xe()
    print("Số chỗ còn trống:", cho_trong)  # 1