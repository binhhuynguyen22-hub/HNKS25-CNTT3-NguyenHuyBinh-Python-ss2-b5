# phân tích 
# tên các biến trong chương trình

# họ tên bệnh nhân dùng patient_name kiểu dữ liệu str
# tuổi bệnh nhân dùng patient_age kiểu dữ liệu int
# nồng độ oxy trong máu dùng spo2_level kiểu dữ liệu float
# nhịp tim dùng heart_rate kiểu dữ liệu int
# có bảo hiểm y tế hay không dùng has_insurance kiểu dữ liệu str

# luồng hoạt động của chương trình
# khi bắt đầu chương trình
# nhập họ tên bệnh nhân
# nhập tuổi bệnh nhân
# nhập nồng độ oxy trong máu
# nhập nhịp tim
# nhập có bảo hiểm y tế hay không

# nếu nồng độ oxy trong máu < 90 hoặc nhịp tim > 120
# thì thông báo báo động đỏ- cấp cứu khẩn
# nếu nồng độ oxy từ 90 tới 95 hoặc nhịp tim từ 100 tới 120
# thì thông báo báo động vàng- cần theo dõi sát
# còn lại thì thông báo xanh - khám thường


# tính viện phí

# mức khám cơ bản là 500k
# nếu tuổi bệnh nhân < 6 hoặc >= 80 thì được miễn phí
# nếu có bảo hiểm y tế thì giảm 50% viện phí
# ngược lại thu 100% viện phí

# thiết kế input 
# input("Nhập họ và tên bệnh nhân: ")
# input("Nhập tuổi bệnh nhân: ")
# input("Nhập nồng độ oxy trong máu: ")
# input("Nhập nhịp tim: ")
# input("Bệnh nhân có bảo hiểm y tế không? (có/không): ")

# triển khai code
patient_name = input("Nhập họ và tên bệnh nhân: ")
patient_age = int(input("Nhập tuổi bệnh nhân: "))
spo2_level = float(input("Nhập nồng độ oxy trong máu: "))
heart_rate = int(input("Nhập nhịp tim: "))
has_insurance = input("Bệnh nhân có bảo hiểm y tế không? (có/không): ")

if spo2_level < 90 or heart_rate > 120:
    triage_level = "RED - Cấp cứu khẩn!"
    print("Báo động:", triage_level)

elif (90 <= spo2_level <= 95) or (100 <= heart_rate <= 120):
    triage_level = "YELLOW - Cần theo dõi sát."
    print("Báo động:", triage_level)

else:
    triage_level = "GREEN - Khám thường."
    print("Báo động:", triage_level)

base_fee = 500000

if patient_age < 6 or patient_age >= 80:
    final_fee = 0

elif has_insurance.lower() == "có":
    final_fee = base_fee * 0.5

else:
    final_fee = base_fee

print(f"Viện phí cuối cùng: {final_fee} VND")

print("log hệ thống")

print(f"patient_name  = {patient_name}")
print(f"patient_age   = {patient_age}")
print(f"spo2_level    = {spo2_level}")
print(f"heart_rate    = {heart_rate}")
print(f"has_insurance = {has_insurance}")
print(f"base_fee      = {base_fee}")
print(f"final_fee     = {final_fee}")
print(f"triage_level  = {triage_level}")