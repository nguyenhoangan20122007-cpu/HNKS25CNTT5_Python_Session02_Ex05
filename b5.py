patient_name = input("Nhập họ và tên: ")
patient_age = int(input("Nhập tuổi: "))
spo2_level = int(input("Nhập nồng độ oxy trong máu"))
heart_rate = int(input("Nhập nhịp tim: "))
has_insurance = input("Bạn có thẻ BHYT không? (Vui lòng chỉ gõ 'yes' hoặc 'no'): ")

if spo2_level < 90 or heart_rate > 120:
    triage = "Cấp cứu khẩn"
elif 90 <= spo2_level <= 95 or 100 <= heart_rate <= 120:
    triage = "Theo dõi sát"
else:
    triage = "Thường"

price = 500000
if patient_age < 6 or patient_age > 80:
    price = 0
    
if has_insurance == "yes":
    price = price/2

print("\n")
print("---Phiếu Khám Bệnh Điện Tử---")
print("\n")
print(f"Họ và tên: {patient_name}")
print(f"Tuổi: {patient_age}")
print(f"Nồng độ oxy trong máu: {spo2_level}")
print(f"Nhịp tim - Nhịp/phút: {heart_rate}")
print(f"Có thẻ Bảo hiểm Y tế không? : {has_insurance}")
print(f"Phân luồng nổi bật : {triage}")
print(f"Viện phí : {price}")

print("\n")
print("---Log hệ thống ---")
print(f"patient_name: {type(patient_name).__name__}")
print(f"patient_age: {type(patient_age).__name__}")
print(f"spo2_level: {type(spo2_level).__name__}")
print(f"heart_rate: {type(heart_rate).__name__}")
print(f"has_insurance: {type(has_insurance).__name__}")