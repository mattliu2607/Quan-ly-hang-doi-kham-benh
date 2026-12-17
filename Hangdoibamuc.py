from Lop_Nut import Nut
class HangDoiBaMuc:
    def __init__(self):
        self.cac_hang = [HangDoi(), HangDoi(), HangDoi()]

    def rong(self):
        for hang in self.cac_hang:
            if not hang.rong():
                return False
        return True

    def them(self, bn):
        self.cac_hang[bn.muc - 1].them(bn)

    def goi_tiep(self):
        for hang in self.cac_hang:
            if not hang.rong():
                return hang.lay()
        return None

    def xoa(self, ma):
        for hang in self.cac_hang:
            bn = hang.xoa(ma)
            if bn is not None:
                return bn
        return None

    def danh_sach(self):
        ket_qua = []
        for hang in self.cac_hang:
            hien = hang.dau
            while hien is not None:
                ket_qua.append(hien.du_lieu)
                hien = hien.tiep
        return ket_qua
