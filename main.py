import sys

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "thucnghiem":
        from thuc_nghiem import chay_thuc_nghiem
        chay_thuc_nghiem()
    else:
        from giao_dien import chay_giao_dien
        chay_giao_dien()
