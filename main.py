# Biến là gì ?
# Quy tắt đặt tên biến
# không bắt đầu bằng số, phân biệt viết hoa với viết thường
# đặt tên k được có khoảng trống, k dùng kí tự đặc biệt
age : int = 20
score = 7.5
name : str = "Cong Anh"
is_male = False

# result = age + int("Tuổi")
# print(result)


# 2010
# Cách 1
# print("Tuổi của tôi sau 10 năm nữa:", year_of_birth + 10)
# Cách 2
# print(f"Tuổi của tôi sau 10 năm nữa {year_of_birth + 10}")
# Cách 3
# print("Tuổi của tôi sau 10 năm nữa:" + str(year_of_birth + 10))

# print(type (year_of_birth))
# yêu cầu: Cho người dùng nhập vào năm sinh, tính toán tuổi sau 7 năm nữa
year_of_birth = int(input("Hãy nhập vào năm sinh của bạn: "))
print("Tuổi của bạn sau 7 năm nữa là", 2026 - year_of_birth + 7)