pass_word = '123456'
for i in range(3):
    pass_word = input("Nhập vào mật khẩu:")
    if pass_word == '123456':
        print("Đăng nhập thành công!!")
        break
    else:
        print("Sai mật khẩu! Vui lòng thử lại.")
# nhập quá 3 lần bị khóa tài khoản
        if i == 2:
            print("Tài khoản của bạn đã bị khóa!!")


