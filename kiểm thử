"Kiem thu. sorted, bisect, dict CHI dung de doi chung."
import bisect
import random

from benh_nhan import BenhNhan, sinh_du_lieu
from hang_doi import DanhSachCoThuTu, HangDoiBaMuc
from quan_ly import PhongKham
from thuat_toan import (CayBST, sap_xep_tron, tim_nhi_phan, tim_cho_qua_lau, lay_khoa_uu_tien, lay_ma)

def danh_sach_ma(ds):
    return [bn.ma for bn in ds]

def kiem_thu_bo_nho():
    mau = [("BN1", 3, 0), ("BN2", 2, 1), ("BN3", 1, 2), ("BN4", 3, 3),
           ("BN5", 1, 4), ("BN6", 2, 5)]
    mong_doi = ["BN3", "BN5", "BN2", "BN6", "BN1", "BN4"]
    for lop in (DanhSachCoThuTu, HangDoiBaMuc):
        hang = lop()
        assert hang.rong() and hang.goi_tiep() is None
        for ma, muc, den in mau:
            hang.them(BenhNhan(ma, "A", muc, den))
        assert danh_sach_ma(hang.danh_sach()) == mong_doi
        thu_tu = []
        while not hang.rong():
            thu_tu.append(hang.goi_tiep().ma)
        assert thu_tu == mong_doi

def kiem_thu_sap_xep_va_tim():
    ds = sinh_du_lieu(2000, 7)
    sao = ds[:]
    random.Random(1).shuffle(xao)
    assert sap_xep_tron(xao, lay_khoa_uu_tien) == sorted(ds, key=lay_khoa_uu_tien)
    theo_muc = lambda bn: bn.muc
    assert sap_xep_tron(xao, theo_muc) == sorted(xao, key=theo_muc)
    theo_ma = sap_xep_tron(xao, lay_ma)
    cac_ma = danh_sach_ma(theo_ma)
    for bn in xao[:200]:
        assert tim_nhi_phan(theo_ma, bn.ma) is theo_ma[bisect.bisect_left(cac_ma, bn.ma)]
    assert tim_nhi_phan(theo_ma, "BN999999") is None
    assert tim_nhi_phan([], "BN000001") is None

def kiem_thu_bst():
    cay = CayBST()
    doi_chung = {}
    ds = sinh_du_lieu(300, 3)
    random.Random(2).shuffle(ds)
    for bn in ds:
        cay.them(bn)
        doi_chung[bn.ma] = bn
    for bn in ds[:150]:
        cay.xoa(bn.ma)
        del doi_chung[bn.ma]
        assert cay.tim(bn.ma) is None
        assert danh_sach_ma(cay.duyet_giua()) == sorted(doi_chung)

def anh_chup(pk):
    cho = [(b.ma, b.muc) for b in pk.hang_cho.danh_sach()]
    kham = danh_sach_ma(pk.da_kham.duyet_giua())
    return cho, kham, pk.hien_tai, pk.so_tiep_theo

def kiem_thu_hoan_tac_va_ngau_nhien():
    pk = PhongKham(30)
    bo_sinh = random.Random(5)
    cac_anh = []
    while len(cac_anh) < 200:
        truoc = anh_chup(pk)
        chon = bo_sinh.randint(1, 3)
        ds = pk.hang_cho.danh_sach()
        if chon == 1:
            pk.tiep_nhan("Thử", bo_sinh.randint(1, 3))
        elif chon == 2 and ds:
            pk.goi_tiep()
        elif chon == 3 and ds:
            bn = bo_sinh.choice(ds)
            pk.doi_muc(bn.ma, bn.muc % 3 + 1)
        else:
            continue
        cac_anh.append(truoc)
        hien = pk.hang_cho.danh_sach()
        assert hien == sorted(hien, key=lay_khoa_uu_tien)
    while cac_anh:
        pk.hoan_tac()
        assert anh_chup(pk) == cac_anh.pop()

def kiem_thu_loi_va_canh_bao():
    pk = PhongKham()
    for ten, muc in (("", 1), ("A", 4)):
        try:
            pk.tiep_nhan(ten, muc)
            raise AssertionError("phai bao loi")
        except ValueError:
            pass
    ds = [BenhNhan("a", "A", 1, 0), BenhNhan("b", "B", 3, 0), BenhNhan("c", "C", 3, 40)]
    assert danh_sach_ma(tim_cho_qua_lau(ds, 61, 60)) == ["b"]
    assert tim_cho_qua_lau(ds, 60, 60) == []

if __name__ == "__main__":
    for ham in (kiem_thu_bo_nho, kiem_thu_sap_xep_va_tim, kiem_thu_bst,
                kiem_thu_hoan_tac_va_ngau_nhien, kiem_thu_loi_va_canh_bao):
        ham()
        print("DAT:", ham.__name__)
