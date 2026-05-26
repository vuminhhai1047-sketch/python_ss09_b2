
# Sau khi chạy dòng lệnh  express_orders.insert(0 , 'GE100-FAST') này thì đoạn code sẽ còn là GE100-FAST GE101 GE102-wrong GE103-CANCEL
# Tại vì khi mà bạn chạy đoạn code thêm GE104 vào cuối list và GE100-FAST vào đầu list thì index của GE102-WRONG sẽ bị sửa index và không là index 1 nữa , mà nó là index 2
# Sau khi chèn GE100-FAST , GE102-WRONG đang nằm ở index thứ 2
# Vì sao ko xóa được express_orders.pop(3) , vì cái pop() là nó trả về một giá trị nên phải tạo ra một biến để chứa nó 
# nếu muốn xóa đơn hàng GE103-CANCEL thì mình nên viết là express_orders.remove(GE103-CANCEL)
# Phương thức pop() ko truyền index thì nó sẽ lấy phần tử ở cuối trong danh sách
# Vì không truyền giá trị index vào pop() nên sai 
# current_order = express_orders.pop(0) muốn lấy đơn hàng đầu thì đây
# Muốn ra kết quả đúng thì cần sử dòng code , sửa mã đơn hàng bị nhập sai , xóa đơn hàng bị khách hủy , và lấy đơn hàng đầu tiên ra để bắt đầu giao


express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]


# Thêm GE104 vào cuối danh sách
express_orders.append('GE104')


# Chèn GE100-FAST vào đầu danh sách vì đây là đơn hỏa tốc
express_orders.insert(0 , 'GE100-FAST')



# Sửa GE102-WRONG thành GE102-UPDATED
express_orders[2] = 'GE102-UPDATED'


# Xóa GE103-CANCEL vì khách đã hủy đơn
express_orders.remove('GE103-CANCEL')

# Lấy đơn hàng đầu tiên ra khỏi danh sách bằng pop(0)
current_order = express_orders.pop(0)

print(f'Danh sách đơn hàng còn lại: {current_order}')
print(f'Danh sách đang giao: {express_orders}')