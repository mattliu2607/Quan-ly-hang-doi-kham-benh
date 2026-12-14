# Quan-ly-hang-doi-kham-benh
"""Giao dien Tkinter. Chi nhan thao tac va hien thi; xu ly nam o quan_ly.py."""
import tkinter as tk
from tkinter import ttk, messagebox
from benh_nhan import TEN_MUC
from quan_ly import PhongKham
from thuat_toan import tim_cho_qua_lau

MAU = ("", "#ffb3b3", "#ffe699", "#c6efce")
COT = ("ma", "ten", "muc", "den", "cho")
TIEU_DE = ("Mã", "Họ tên", "Mức", "Phút đến", "Đã chờ (phút)")

class GiaoDien:
  def_ init_(self, cua_so):
    self.cua_so = cua_so
    self.pk = PhongKham(so_ban_dau=30, seed=42)
    cua_so.title("Hàng đợi khám bệnh có ưu tiên")

    nhap = tk.Frame(cua_so)
    nhap.pack(padx=8, pady=4, anchor="w")
    tk.Label(nhap, text="Họ tên").pack(side="left")
    self.o_ten = tk.Entry(nhap, width= 24)
    self.o_ten.pack(side="left", padx=4)
    tk.Label(nhap, text="Mức (1-3)").pack(side="left")
    self.o_muc = ttk.Combobox(nhap, values=(1, 2, 3), width=3)
    self.o_muc.set(3)
    self.o_muc.pack(side="left", padx=4)
    tk.Label(nhap, text="Mã tìm").pack(side="left")
    self.o_ma = tk.Entry(nhap, width=10)
    self.o_ma.pack(side="left", padx=4)
    tk.Label(nhap, text="Ngưỡng chờ (phút)").pack(side="left")
    self.o_nguong = tk.Entry(nhap, width=5)
    self.o_nguong.insert(0, "60")
    self.o_nguong.pack(side="left", padx=4)

    nut = tk.Frame(cua_so)
    nut.pack(padx=8, pady=4, anchor="w")
    cac_nut = [("Tiếp nhận", self.tiep_nhan), ("Gọi tiếp", self.goi_tiep), ("Đổi mức ưu tiên", self.doi_muc), ("Hoàn tác", self.hoan_tac), ("Tìm theo mã", self.tim), ("DS đã khám", self.xem_da_kham), ("Thống kê / cảnh báo", self.cap_nhat)]
    for chu, ham in cac_nut:
      tk.Button(nut, text=chu, command=ham).pack(side="left", padx=2)
    self.bang = ttk.Treeview(cua_so, columns=COT, show="headings", height=18)
    for i in range(len(COT)):
      self.bang.heading(COT[i], text=TIEU_DE[i])
      self.bang.column(COT[i], width=140)
    for muc in (1, 2, 3):
      self.bang.tag_configure("muc" + str(muc), background=MAU[muc])
    self.bang.pack(padx=8, pady=6, fill="x")
    self.cap_nhat()

  def doc_muc(self):
    try:
      return int(self.o_muc.get())
    except ValueError:
      raise ValueError("Mức ưu tiên phải là số 1, 2 hoặc 3.")

  def doc_nguong(self):
    """Nguong khong hop le thi bao loi va dung 60."""
    chu = self.o_nguong.get().strip()
    if chu.isdecimal():
      return int(chu)
    messagebox.showerror("Lỗi", "Ngưỡng phải là số nguyên không âm. Dùng 60.")
    self.o_nguong.delete(0,"end")
    self.o_nguong.insert(0, "60")
    return 60
  def cap_nhat(self):
    """Ve lai bang cho va khu vuc thong ke. O(n)."""
    nguong = self.doc_nguong()
    self.bang.delete(*self.bang.get_children())
    ds = self.pk.danh_sach_cho()
    for bn in ds:
      self.bang.insert("", "end", iid=bn.ma, tags=("muc" + str(bn.muc),),
                      values=(bn.ma, bn.ho_ten, TEN_MUC[bn.muc],
                              bn.thoi_diem_den,
                              bn.thoi_gian_cho(self.pk.hien_tai)))
    dong = ["Giờ mô phỏng: phút %d. Đang chờ: %d" % (self.pk.hien_tai, len(ds))]
    for muc, so, tb, lon_nhat in self.pk.thong_ke():
      dong.append("%s: %d người, chờ TB %.1f, lâu nhất %d phút" % (TEN_MUC[muc], so, tb, lon_nhat))
    qua_lau = tim_cho_qua_lau(ds, self.pk.hien_tai, nguong)
    dong.append("CẢNH BÁO: %d người mức 2-3 chờ quá %d phút" % (len(qua_lau), nguong))
    for bn in qua_lau:
      dong.append(" %s chờ %d phút -> đề xuất xem xét tăng lên mức %d" % (bn.ma, bn.thoi_gian_cho(self.pk.hien_tai), bn.muc -1 )
    self.o_thong_ke.delete("1.0", "end")
    self.o_thong_ke.insert("end", "\n",join(dong))
  def tiep_nhan(self):
    try:
      bn = self.pk.tiep_nhan(self.o_ten.get(), self.doc_muc())
    except ValueError as loi:
      messagebox.showerror("Lỗi", str(loi))
      return
    self.o_ten.delete(0, "end")
    self.cap_nhat()
    messagebox.showinfo("Đã tiếp nhận", bn.mo_ta()0

  def goi_tiep(self):
    bn = self.pk.goi_tiep()
    self.cap_nhat()
    if bn is None:
      messagebox.showinfo("Thông báo", "Hàng đợi rỗng")
    else:
      messagebox.showinfo("Mời vào khám", bn.mo_ta())

  def doi_muc(self):
    """Doi muc cua dong dang chon sang muc trong o 'Muc', co xac nhan."""
    chon = self.bang.selection()
    if not chọn:
      messagebox.showerror("Lỗi", "Hãy chọn một bệnh nhân trong bảng.")
      return
    try:
      muc = self.doc_muc()
      if not messagebox.askyesno("Xác nhận", "Đổi %s sang mức %d?" % (chon[0], muc)):
        return
      self.pk.doi_muc(chon[0], muc)
    except ValueError as loi:
      messagebox.showerror("Lỗi", str(loi))
      return
    self.cap_nhat()
    messagebox.showinfo("Thông báo", "Đã đặt %s ở mức %d." % (chon[0], muc))

  def hoan_tac(self):
    thong_bao = self.pk.hoan_tac()
    self.cap_nhat()
    messagebox.showinfo("Hoàn tác", thong_bao)

  def tim(self):
    bn = self.pk.tim_theo_ma(self.o_ma.get())
    if bn is None:
      messagebox.showinfo("Kết quả", "Không tìm thấy bệnh nhân.")
      return
    trang_thai = "Đang chờ"
    if bn.thoi_diem_goi is not None:
      trang_thai = "Đã gọi ở phút %d" % bn.thoi_diem_goi
    messagebox.showinfo("Kết quả", bn.mo_ta() + "\n" + trang_thai)

  def xem_da_kham(self):
    """In danh sach da kham bang duyet cay de quy."""
    dong = ["DANH SÁCH ĐÃ KHÁM (theo mã):"]
    for bn in self.pk.da_kham.duyet_giua():
      dong.append(bn.mo_ta())
    self.o_thong_ke.delete("1.0", "end")
    self.o_thong_ke.insert("end", "\n".join(dong))

def chay_giao_dien()
  cua_so = tk.Tk()
  GiaoDien(cua_so)
  cua_so.mainloop()
    
    
