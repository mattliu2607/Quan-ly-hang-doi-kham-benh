from Lop_Nut import Nut
class DanhSachCoThuTu:

    def __init__(self):
        self.dau = None

    def rong(self):
        return self.dau is None

    def them(self, bn):
        nut_moi = Nut(bn)
        khoa = bn.khoa_uu_tien()
        truoc = None
        hien = self.dau
        while hien is not None and hien.du_lieu.khoa_uu_tien() <= khoa:
            truoc = hien
            hien = hien.tiep
        nut_moi.tiep = hien
        if truoc is None:
            self.dau = nut_moi
        else:
            truoc.tiep = nut_moi

    def goi_tiep(self):
        if self.dau is None:
            return None
        bn = self.dau.du_lieu
        self.dau = self.dau.tiep
        return bn

    def xoa(self, ma):
        truoc = None
        hien = self.dau
        while hien is not None:
            if hien.du_lieu.ma == ma:
                if truoc is None:
                    self.dau = hien.tiep
                else:
                    truoc.tiep = hien.tiep
                return hien.du_lieu
            truoc = hien
            hien = hien.tiep
        return None

    def danh_sach(self):
        ket_qua = []
        hien = self.dau
        while hien is not None:
            ket_qua.append(hien.du_lieu)
            hien = hien.tiep
        return ket_qua


class HangDoi:
    def __init__(self):
        self.dau = None
        self.cuoi = None

    def rong(self):
        """O(1)."""
        return self.dau is None

    def them(self, bn):
        nut_moi = Nut(bn)
        khoa = bn.khoa_uu_tien()
        if self.dau is None:
            self.dau = nut_moi
            self.cuoi = nut_moi
        elif self.cuoi.du_lieu.khoa_uu_tien() <= khoa:
            self.cuoi.tiep = nut_moi
            self.cuoi = nut_moi
        elif khoa < self.dau.du_lieu.khoa_uu_tien():
            nut_moi.tiep = self.dau
            self.dau = nut_moi
        else:
            truoc = self.dau
            while truoc.tiep.du_lieu.khoa_uu_tien() <= khoa:
                truoc = truoc.tiep
            nut_moi.tiep = truoc.tiep
            truoc.tiep = nut_moi

    def lay(self):
        if self.dau is None:
            return None
        bn = self.dau.du_lieu
        self.dau = self.dau.tiep
        if self.dau is None:
            self.cuoi = None
        return bn

    def xoa(self, ma):
        truoc = None
        hien = self.dau
        while hien is not None:
            if hien.du_lieu.ma == ma:
                if truoc is None:
                    self.dau = hien.tiep
                else:
                    truoc.tiep = hien.tiep
                if hien is self.cuoi:
                    self.cuoi = truoc
                return hien.du_lieu
            truoc = hien
            hien = hien.tiep
        return None


