"""Xu ly nghiep vu phong kham (khong phu thuoc giao dien)."""
from benh_nhan import BenhNhan, sinh_du_lieu, tao_ma
from hang_doi import HangDoiBaMuc
from thuat_toan import (CayBST, NganXep, sap_xep_tron, tim_nhi_phan, lay_ma, lay_khoa_uu_tien)

PHUT_MOI_LUOT = 3

class PhongKham:
  def_init_(self, so_ban_dau=0, seed=42):
    self.hang_cho = HangDoiBaMuc()
    self.da_kham = CayBST()
    self.lich_su = NganXep()
    self.hien_tai = 0
    self.so_tiep_theo = so_ban_dau + 1
    for bn in sinh_du_lieu(so_ban_dau, seed):
      self.hang_cho.them(bn)
      self.hien_tai = bn.thoi_diem_den

  def tiep_nhan(self, ho_ten, muc):
    """Them benh nhan moi, den tai gio hien tai. Loi dau vao -> ValueError."""
    ho_ten = ho_ten.strip()
    if ho_ten == "":
      raise ValueError("Họ tên không được để trống.")
    if muc not in (1, 2, 3):
      raise ValueError("Mức ưu tiên phải là 1, 2 hoặc 3.")
    bn = BenhNhan(tao_ma(self.so_tiep_theo), ho_ten, muc, self.hien_tai)
    self.so_tiep_theo +=1
    self.hang_cho.them(bn)
    self.lich_su.day(("them", bn, None))
    return bn

  def goi_tiep(self):
    """Goi nguoi tiep theo; dong ho tang PHUT_MOI_LUOT sau khi goi."""
    bn = self.hang_cho.goi_tiep()
    if bn is None:
      return None
    bn.thoi_diem_goi = self.hien_tai
    self.da_kham.them(bn)
    self.lich_su.day(("goi", bn, None))
    self.hien_tai += PHUT_MOI_LUOT
    return bn

  def doi_muc(self, ma, muc_moi):
    """Go khoi hang, doi muc, chen lai (van giu thoi diem den). O(n)."""
    if muc_moi not in (1, 2, 3):
      raise ValueError("Mức ưu tiên phải là 1, 2 hoặc 3.")
    bn = self.hang_cho.xoa(ma)
    if bn is None:
      raise ValueError("Không có mã này trong hàng chờ.")
    muc_cu = bn.muc
    bn.muc = muc_moi
    self.hang_cho.them(bn)
    if muc_cu != muc_moi:
      self.lich_su.day(("doi", bn, muc_cu))
    return bn

  def hoan_tac(self):
    """Lay thao tac gan nhat khoi ngan xep va lam nguoc lai."""
    thao_tac = self.lich_su.lay()
    if thao_tac is None:
      return "Không có thao tác để hoàn tác."
    loai, bn, muc_cu = thao_tac
    if loai == "them":
      self.hang_cho.xoa(bn.ma)
      self.so_tiep_theo -= 1
      return "Đã hủy tiếp nhận" + bn.ma
    if loai == "goi":
      self.da_kham.xoa(bn.ma)
      self.hien_tai -= PHUT_MOI_LUOT
      bn.thoi_diem_goi = None
      self.hang_cho.them(bn)
      return "Đã đưa" + bn.ma + "trở lại hàng chờ"
    self.hang_cho.xoa(bn.ma)
    bn.muc = muc_cu
    self.hang_cho.them(bn)
    return "Đã trả" + bn.ma + "về mức" + str(muc_cu)

  def tim_theo_ma(self, ma):
    """Binary Search tren toan bo benh nhan (dang cho + da kham).
    Phai sap xep truoc nen tong O(n logn); rieng buoc tim O(log n)."""
    tat_ca = self.hang_cho.danh_sach() + self.da_kham.duyet_giua()
    return tim_nhi_phan(sap_xep_tron(tat_ca, lay_ma), ma.strip().upper())

  def danh_sach_cho(self):
    """Danh sach cho, sap xep on dinh (merge sort) theo muc roi gio den. O(n logn)."""
    return sap_xep_tron(self.hang_cho.danh_sach(), lay_khoa_uu_tien)

  def thong_ke(self):
    """Voi moi muc: (muc, so nguoi dang cho, cho TB, cho lau nhat). O(n)."""
    ds = self.hang_cho.danh_sach()
    ket_qua = []
    for muc in (1, 2, 3):
      tg = []
      for bn in ds:
        if bn.muc == muc:
          tg.append(bn.thoi_gian_cho(self,hien_tai))
      if tg:
        ket_qua.append((muc, len(tg), sum(tg) / len(tg), max(tg)))
      else:
        ket_qua.append((muc, 0, 0, 0))
    return ket_

