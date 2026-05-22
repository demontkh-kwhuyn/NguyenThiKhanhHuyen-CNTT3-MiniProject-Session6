total_quantity = 0
count = 0
while True:
    quantity_box = int(input("Nhập vào số lượng hàng "))
    if quantity_box < 0:
        print("Số lượng không hợp lệ, bỏ qua thùng này!")
    elif quantity_box == 0:
        print("Đã đếm xong")
        break
    else:
        count +=1
        total_quantity += quantity_box
print("Tổng số thùng hàng hợp lệ đã đếm: ",count)
print("Tổng số lượng sản phầm: ",total_quantity)