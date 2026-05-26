express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]

express_orders.append("GE104")
express_orders.insert(0,"GE100-FAST")
express_orders[2] = "GE102-UPDATED"
express_orders.remove("GE103-CANCEL")
current_order = express_orders.pop(0)

print(f"Danh sách đơn hàng còn lại: {express_orders}")
print(f"Đơn hàng đang giao: {current_order}")

'''
Lỗi đang gặp phải và cách sửa 
lúc sửa mã đơn hàng, phần index đang không được chuẩn xác. Trước đó vì đã có 1 mã đơn mới được bổ sung vào vị trí index 0 
nên những dữ liệu ở mảng khai báo sẵn sẽ bị lùi lại 1 số của index nên cập nhật ở vị trí index 2 
Vì đề yêu cầu Lấy đơn hàng đầu tiên ra khỏi danh sách bằng nên cần dùng pop ở index 0 thay vì pop() -> lệnh lấy  phần tử cuối cùng 
'''
'''
Trả lời câu hỏi:
Sau khi chạy dòng lệnh dưới đây, danh sách express_orders thay đổi như thế nào?
express_orders.insert(0, "GE100-FAST")
    thêm vào vị trí index 0 với giá trị GE100-FAST
Sau khi chèn "GE100-FAST" vào đầu danh sách, "GE102-WRONG" đang nằm ở index nào?
    index số 2
Vì sao dòng sau không xóa đúng đơn hàng bị hủy?
express_orders.pop(3)
    vì pop là lệnh lấy ra phần tử chứ Không phải xóa
Nếu muốn xóa đúng đơn hàng "GE103-CANCEL", nên dùng remove() như thế nào?
    express_orders.remove("GE103-CANCEL")
Phương thức pop() không truyền index sẽ lấy phần tử ở đâu trong danh sách?
    phần tử cuối cùng

'''