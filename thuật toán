"" sap xep,tim kiem, ngan xep, cay BST, phat hien cho qua lau ""
from Lop_Nut import Nut

def lay_khoa_uu_tien(bn):
  return bn.khoa_uu_tien()

def lay_ma(bn):
  return bn.ma

def sap_xep_tron(ds, ham_khoa):
  if len(ds) <= 1:
    return ds[:]
  giua = len(ds) //2
  trai = sap_xep_tron(ds[:giua], ham_khoa)
  phai = sap_xep_tron(ds[giua:], ham_khoa)
  ket_qua = []
  i = 0
  j = 0
  while i < len(trai) and j < len(phai):
      if ham_khoa(trai[i]) <= ham_khoa(phai[j]):
        ket_qua.append(trai[i])
        i += 1
      else:
        ket_qua.append(phai[j])
        j += 1
  ket_qua.extend(trai[i:])
  ket_qua.extend(phai[j:])
  return ket_qua

def tim_nhi_phan(ds_theo_ma, ma):
  trai = 0
  phai = len(ds_theo_ma) - 1
  while trai <= phai:
    giua = (trai + phai) // 2
    if ds_theo_ma[giua].ma == ma:
      return ds_theo_ma[giua]
    if ds_theo_ma[giua].ma < ma: 
      trai = giua + 1
    else:
      phai = giua - 1
  return None

class NganXep:
  def __init__(self):
    self.dinh = None

  def rong(self):
    return self.dinh is None

  def day(self, du_lieu):
      nut = Nut(du_lieu)
      nut.tiep = self.dinh
      self.dinh = nut

  def lay(self):
      if self.dinh is None:
          return None
      du_lieu = self.dinh.du_lieu
      self.dinh = self.dinh.tiep
      return du_lieu

class NutCay:
    def __init__(self, bn):
        self.bn = bn
        self.trai = None
        self.phai = None

class CayBST:
  def __init__(self):
        self.goc = None

  def them(self, bn):
    if self.goc is None:
      self.goc = NutCay(bn)
      return
    hien = self.goc
    while True:
      if bn.ma < hien.bn.ma:
        if hien.trai is None:
            hien.trai = NutCay(bn)
            return 
        hien = hien.trai
      else:
        if hien.phai is None:
          hien.phai = NutCay(bn)
          return
        hien = hien.phai

  def tim(self, ma):
    hien = self.goc
    while hien is not None:
      if ma == hien.bn.ma:
        return hien.bn
      if ma < hien.bn.ma:
        hien = hien.trai
      else:
        hien = hien.phai
    return None

  def xoa(self, ma):
    cha = None
    hien = self.goc
    while hien is not None and hien.bn.ma != ma:
      cha = hien
      if ma < hien.bn.ma:
        hien = hien.trai
      else:
        hien = hien.phai
    if hien is None:
      return

    if hien.trai is not None and hien.phai is not None:
      cha_the = hien
      the = hien.phai
      while the.trai is not None:
        cha_the = the
        the = the.trai
      hien.bn = the.bn
      cha = cha_the
      hien = the
    con = hien.trai
    if con is None:
      con = hien.phai
    if cha is None:
      self.goc = con
    elif cha.trai is hien:
      cha.trai = con
    else:
      cha.phai = con

  def duyet_giua(self):
    ket_qua = []
    self._duyet(self.goc, ket_qua)
    return ket_qua

  def _duyet(self, nut, ket_qua):
      if nut is None:               
        return
      self._duyet(nut.trai, ket_qua)
      ket_qua.append(nut.bn)
      self._duyet(nut.phai, ket_qua)


def tim_cho_qua_lau(ds_cho, hien_tai, nguong):
  ket_qua = []
  for bn in ds_cho:
    if bn.muc > 1 and bn.thoi_gian_cho(hien_tai) > nguong:
      ket_qua.append(bn)
  return ket_qua
