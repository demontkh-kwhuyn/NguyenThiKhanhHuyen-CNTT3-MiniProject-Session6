price = int (input("Nhập vào đơn giá: "))
quantity = int(input("Nhập vào số lượng: "))
sum_total = price * quantity
if sum_total >= 1000000:
    sum_total*0.9
    print("Khách hàng được giảm giá!!")
else:
    print("Khách hàng không được giảm giá")

print("Số tiền khách hàng phải trả: ",sum_total)