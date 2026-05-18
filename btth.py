import random

patient_name = input("Nhập tên bệnh nhân: ")
gender = input("Nhập giới tính: ")
birth_year = int(input("Nhập năm sinh: "))
phone = input("Nhập số điện thoại: ")
email = input("Nhập email: ")
symptoms = input("Nhập triệu chứng ban đầu: ")
fee = float(input("Nhập chi phí khám: "))

random_number = random.randint(100, 999)
patient_id = f"BN{birth_year}{random_number}"

print(f"""
--- THẺ BỆNH NHÂN ---
Mã BN      : {patient_id}

Tên        : {patient_name} ({type(patient_name).__name__})
Giới tính  : {gender} ({type(gender).__name__})
Năm sinh   : {birth_year} ({type(birth_year).__name__})
Điện thoại : {phone} ({type(phone).__name__})
Email      : {email} ({type(email).__name__})
Triệu chứng: {symptoms} ({type(symptoms).__name__})
Chi phí    : {fee} VND ({type(fee).__name__})
""")