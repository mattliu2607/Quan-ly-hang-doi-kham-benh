# Mô phỏng Hàng đợi Khám bệnh có Ưu tiên (Chủ đề 05)

Cài đặt chương trình mô phỏng luồng tiếp nhận, xếp hàng, gọi khám, đổi mức ưu tiên, hoàn tác và thống kê thời gian chờ cho phòng khám giả lập (3 mức: Cấp cứu, Người cao tuổi, Thông thường)

## Điểm chính
* **Hai cách cài đặt hàng đợi ưu tiên:** Danh sách móc nối có thứ tự và hàng đợi FIFO theo từng mức ưu tiên (tự cài đặt; `sorted`, `bisect`, `dict` chỉ dùng để đối chứng)
* **Thuật toán & cấu trúc dữ liệu lõi:** Sắp xếp ổn định theo mức ưu tiên và thời điểm đến, cây BST theo mã bệnh nhân, duyệt đệ quy in danh sách đã khám, ngăn xếp hoàn tác gọi nhầm và phát hiện chờ quá lâu
* **Giao diện, kiểm thử & thực nghiệm:** Giao diện tương tác (tô màu theo mức ưu tiên, tiếp nhận, gọi tiếp, đổi mức, hoàn tác, thống kê), bộ kiểm thử và thực nghiệm với seed cố định kèm biểu đồ
