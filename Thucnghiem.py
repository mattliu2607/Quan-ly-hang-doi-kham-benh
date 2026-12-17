"""Do thoi gian thuat toan (khong tinh giao dien) va ve bieu do."""
import time
import matplotlib.pyplot as plt

from benh_nhan import sinh_du_lieu, TEN_MUC
from hang_doi import DanhSachCoThuTu, HangDoiBaMuc

CAC_N = [1000, 10000, 100000]


def do_mot_lan(lop_hang_doi, du_lieu):
    """Dau ra: (giay them tat ca, giay lay tat ca)."""
    hang = lop_hang_doi()
    bat_dau = time.perf_counter()
    for bn in du_lieu:
        hang.them(bn)
    t_them = time.perf_counter() - bat_dau
    bat_dau = time.perf_counter()
    while not hang.rong():
        hang.goi_tiep()
    t_lay = time.perf_counter() - bat_dau
    return t_them, t_lay


def do_thoi_gian():
    """Dau ra: list (n, ten cach, giay them, giay lay, so lan do).
    n = 100000 voi cach 1 rat cham (O(n^2)) nen chi do 1 lan.
    """
    ket_qua = []
    for n in CAC_N:
        du_lieu = sinh_du_lieu(n, 42)          # cung du lieu cho ca hai cach
        for ten, lop in (("Cach 1", DanhSachCoThuTu), ("Cach 2", HangDoiBaMuc)):
            so_lan = 5
            if n == 100000 and lop is DanhSachCoThuTu:
                so_lan = 1
            tong_them = 0
            tong_lay = 0
            for i in range(so_lan):
                t_them, t_lay = do_mot_lan(lop, du_lieu)
                tong_them += t_them
                tong_lay += t_lay
            dong = (n, ten, tong_them / so_lan, tong_lay / so_lan, so_lan)
            print("n=%d %s: them %.6f s, lay %.6f s (%d lan)" % dong, flush=True)
            ket_qua.append(dong)
    return ket_qua


def mo_phong(n=1000, seed=42, phut_kham=3):
    """Mot bac si, moi luot kham phut_kham phut.
    Dau ra: 3 list thoi gian cho cua muc 1, 2, 3.
    """
    du_lieu = sinh_du_lieu(n, seed)
    hang = HangDoiBaMuc()
    thoi_gian_cho = [[], [], []]
    dong_ho = 0
    i = 0
    while i < n or not hang.rong():
        if hang.rong() and dong_ho < du_lieu[i].thoi_diem_den:
            dong_ho = du_lieu[i].thoi_diem_den      # bac si ranh, doi nguoi den
        while i < n and du_lieu[i].thoi_diem_den <= dong_ho:
            hang.them(du_lieu[i])
            i += 1
        bn = hang.goi_tiep()
        bn.thoi_diem_goi = dong_ho
        thoi_gian_cho[bn.muc - 1].append(bn.thoi_gian_cho(dong_ho))
        dong_ho += phut_kham
    return thoi_gian_cho


def ve_log_log(ket_qua, cot, tieu_de, ten_file):
    """cot = 2: thoi gian them; cot = 3: thoi gian lay."""
    plt.figure()
    for ten in ("Cach 1", "Cach 2"):
        x = []
        y = []
        for dong in ket_qua:
            if dong[1] == ten:
                x.append(dong[0])
                y.append(dong[cot])
        nhan = "Danh sách móc nối có thứ tự" if ten == "Cach 1" else "Ba hàng đợi"
        plt.loglog(x, y, marker="o", label=nhan)
    plt.title(tieu_de)
    plt.xlabel("Số bệnh nhân n (thang log)")
    plt.ylabel("Tổng thời gian (giây, thang log)")
    plt.legend()
    plt.grid(True)
    plt.savefig(ten_file, dpi=150)
    plt.close()


def ve_bieu_do_cho():
    """Bieu do cot (trung binh) va boxplot thoi gian cho, n=1000."""
    du_lieu = mo_phong()
    nhan = [TEN_MUC[1], TEN_MUC[2], TEN_MUC[3]]
    trung_binh = []
    for ds in du_lieu:
        trung_binh.append(sum(ds) / len(ds))
    for i in range(3):
        print("%s: %d nguoi, cho TB %.2f, lon nhat %d phut"
              % (nhan[i], len(du_lieu[i]), trung_binh[i], max(du_lieu[i])))
    mau = ["#e06666", "#f1c232", "#6aa84f"]

    plt.figure()
    plt.bar(nhan, trung_binh, color=mau)
    plt.title("Thời gian chờ trung bình theo mức (n=1000, seed=42)")
    plt.xlabel("Mức ưu tiên")
    plt.ylabel("Phút")
    plt.savefig("cho_trung_binh.png", dpi=150)
    plt.close()

    plt.figure()
    plt.boxplot(du_lieu)
    plt.xticks([1, 2, 3], nhan)
    plt.title("Phân bố thời gian chờ (n=1000, seed=42)")
    plt.xlabel("Mức ưu tiên (vạch giữa: trung vị; chấm: ngoại lai)")
    plt.ylabel("Phút")
    plt.savefig("boxplot_cho.png", dpi=150)
    plt.close()


def chay_thuc_nghiem():
    ve_bieu_do_cho()
    print("Đang đo thời gian, n=100000 với cách 1 có thể mất vài phút...", flush=True)
    ket_qua = do_thoi_gian()
    ve_log_log(ket_qua, 2, "Thời gian thêm n bệnh nhân", "thoi_gian_them.png")
    ve_log_log(ket_qua, 3, "Thời gian lấy hết n bệnh nhân", "thoi_gian_lay.png")
    print("Đã lưu 4 biểu đồ PNG.")
"""Do thoi gian thuat toan (khong tinh giao dien) va ve bieu do."""
import time
import matplotlib.pyplot as plt

from benh_nhan import sinh_du_lieu, TEN_MUC
from hang_doi import DanhSachCoThuTu, HangDoiBaMuc

CAC_N = [1000, 10000, 100000]


def do_mot_lan(lop_hang_doi, du_lieu):
    """Dau ra: (giay them tat ca, giay lay tat ca)."""
    hang = lop_hang_doi()
    bat_dau = time.perf_counter()
    for bn in du_lieu:
        hang.them(bn)
    t_them = time.perf_counter() - bat_dau
    bat_dau = time.perf_counter()
    while not hang.rong():
        hang.goi_tiep()
    t_lay = time.perf_counter() - bat_dau
    return t_them, t_lay


def do_thoi_gian():
    """Dau ra: list (n, ten cach, giay them, giay lay, so lan do).
    n = 100000 voi cach 1 rat cham (O(n^2)) nen chi do 1 lan.
    """
    ket_qua = []
    for n in CAC_N:
        du_lieu = sinh_du_lieu(n, 42)          # cung du lieu cho ca hai cach
        for ten, lop in (("Cach 1", DanhSachCoThuTu), ("Cach 2", HangDoiBaMuc)):
            so_lan = 5
            if n == 100000 and lop is DanhSachCoThuTu:
                so_lan = 1
            tong_them = 0
            tong_lay = 0
            for i in range(so_lan):
                t_them, t_lay = do_mot_lan(lop, du_lieu)
                tong_them += t_them
                tong_lay += t_lay
            dong = (n, ten, tong_them / so_lan, tong_lay / so_lan, so_lan)
            print("n=%d %s: them %.6f s, lay %.6f s (%d lan)" % dong, flush=True)
            ket_qua.append(dong)
    return ket_qua


def mo_phong(n=1000, seed=42, phut_kham=3):
    """Mot bac si, moi luot kham phut_kham phut.
    Dau ra: 3 list thoi gian cho cua muc 1, 2, 3.
    """
    du_lieu = sinh_du_lieu(n, seed)
    hang = HangDoiBaMuc()
    thoi_gian_cho = [[], [], []]
    dong_ho = 0
    i = 0
    while i < n or not hang.rong():
        if hang.rong() and dong_ho < du_lieu[i].thoi_diem_den:
            dong_ho = du_lieu[i].thoi_diem_den      # bac si ranh, doi nguoi den
        while i < n and du_lieu[i].thoi_diem_den <= dong_ho:
            hang.them(du_lieu[i])
            i += 1
        bn = hang.goi_tiep()
        bn.thoi_diem_goi = dong_ho
        thoi_gian_cho[bn.muc - 1].append(bn.thoi_gian_cho(dong_ho))
        dong_ho += phut_kham
    return thoi_gian_cho


def ve_log_log(ket_qua, cot, tieu_de, ten_file):
    """cot = 2: thoi gian them; cot = 3: thoi gian lay."""
    plt.figure()
    for ten in ("Cach 1", "Cach 2"):
        x = []
        y = []
        for dong in ket_qua:
            if dong[1] == ten:
                x.append(dong[0])
                y.append(dong[cot])
        nhan = "Danh sách móc nối có thứ tự" if ten == "Cach 1" else "Ba hàng đợi"
        plt.loglog(x, y, marker="o", label=nhan)
    plt.title(tieu_de)
    plt.xlabel("Số bệnh nhân n (thang log)")
    plt.ylabel("Tổng thời gian (giây, thang log)")
    plt.legend()
    plt.grid(True)
    plt.savefig(ten_file, dpi=150)
    plt.close()


def ve_bieu_do_cho():
    """Bieu do cot (trung binh) va boxplot thoi gian cho, n=1000."""
    du_lieu = mo_phong()
    nhan = [TEN_MUC[1], TEN_MUC[2], TEN_MUC[3]]
    trung_binh = []
    for ds in du_lieu:
        trung_binh.append(sum(ds) / len(ds))
    for i in range(3):
        print("%s: %d nguoi, cho TB %.2f, lon nhat %d phut"
              % (nhan[i], len(du_lieu[i]), trung_binh[i], max(du_lieu[i])))
    mau = ["#e06666", "#f1c232", "#6aa84f"]

    plt.figure()
    plt.bar(nhan, trung_binh, color=mau)
    plt.title("Thời gian chờ trung bình theo mức (n=1000, seed=42)")
    plt.xlabel("Mức ưu tiên")
    plt.ylabel("Phút")
    plt.savefig("cho_trung_binh.png", dpi=150)
    plt.close()

    plt.figure()
    plt.boxplot(du_lieu)
    plt.xticks([1, 2, 3], nhan)
    plt.title("Phân bố thời gian chờ (n=1000, seed=42)")
    plt.xlabel("Mức ưu tiên (vạch giữa: trung vị; chấm: ngoại lai)")
    plt.ylabel("Phút")
    plt.savefig("boxplot_cho.png", dpi=150)
    plt.close()


def chay_thuc_nghiem():
    ve_bieu_do_cho()
    print("Đang đo thời gian, n=100000 với cách 1 có thể mất vài phút...", flush=True)
    ket_qua = do_thoi_gian()
    ve_log_log(ket_qua, 2, "Thời gian thêm n bệnh nhân", "thoi_gian_them.png")
    ve_log_log(ket_qua, 3, "Thời gian lấy hết n bệnh nhân", "thoi_gian_lay.png")
    print("Đã lưu 4 biểu đồ PNG.")
