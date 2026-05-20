total_pay = float(input('Nhập tổng tiền ban đầu: '))
discount = total_pay * 0.1
pay_after_discount = total_pay * 0.9

print('--- HOÁ ĐƠN THANH TOÁN RIKKEI STORE ---')
if total_pay > 500000:
    print(f'Số tiền được giảm giá: {discount} VNĐ')
    print(f'Tổng tiền khách phải trả: {pay_after_discount} VNĐ')
else:
    print(f'Tổng tiền khách phải trả: {total_pay}')