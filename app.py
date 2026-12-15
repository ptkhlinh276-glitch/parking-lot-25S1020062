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
    pass 
 
 
if __name__ == "__main__":
    print("Quản lý nhà gửi xe")
    print("Gửi xe máy 75F1-12345:", gui_xe("75F1-12345", "xe_may", 8))    # True
    print("Gửi trùng biển số:", gui_xe("75F1-12345", "xe_may", 9))        # False
    print("Gửi loại không hợp lệ:", gui_xe("75B-11111", "xe_dap", 9))     # False
    print("Gửi ô tô 75A-67890:", gui_xe("75A-67890", "o_to", 9))          # True
    print("Gửi xe thứ 3:", gui_xe("75F1-99999", "xe_may", 10))            # True
    print("Gửi khi bãi đầy:", gui_xe("75F1-88888", "xe_may", 11))         # False