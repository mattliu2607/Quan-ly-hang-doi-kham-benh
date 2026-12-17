import random
TEN_MUC = ("", "Cấp cứu", "Người cao tuổi", "Thông thường") 
HO = ["Nguyễn", "Trần", "Lê", "Phạm", "Hoàng", "Vũ", "Đặng", "Bùi"]
DEM = ["Văn", "Thị", "Minh", "Thu", "Đức", "Ngọc"]
TEN = ["An", "Bình", "Chi", "Dũng", "Hà", "Khoa", "Lan", "Nam", "Phúc", "Trang"]

class Benh_Nhan:
 def __init__(self, ma, ho_ten, muc, thoi_diem_den):
  self.ma=ma
  self.ho_ten=ho_ten
  self.muc=muc
  self.thoi_diem_den=thoi_diem_den
  self.thoi_diem_goi=None
 def khoa_uu_tien(self):
  return (self.muc, self.thoi_diem_den, self.ma)
 def thoi_gian_cho(self, hien_tai):
  if self.thoi_diem_goi is not None:
   return self.thoi_diem_goi - self.thoi_diem_den
  else:
   return hien_tai - thoi_diem_den
 def mo_ta( self):
   return f'{self.ma} | {self.ho_ten} | Mức {self.muc} | Đến phút {self.thoi_diem_den}'
def tao_ma(so):
 return f'BN{so:06d}'
