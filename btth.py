# import random để tạo số ngẫu nhiên
import random
# nhập tên bệnh nhân
patient_name = input('nhập tên bệnh nhân: ')
# nhập giới tính
gender = input('nhập giới tính: ')
# int ép kiểu năm sinh sang số nguyên
birth_year = int(input('nhập năm sinh: '))
# nhập số điện thoại
phone_number = input('nhập số điện thoại: ')
# nhập email
email = input('nhập email: ')
# nhập triệu chứng ban đầu
symptom = input('nhập triệu chứng ban đầu: ')
# float ép kiểu chi phí sang số thực
medical_fee = float(input('nhập chi phí khám: '))
# randomrandint tạo 3 số ngẫu nhiên
random_number = random.randint(100, 999)
# tạo mã bệnh nhân theo cấu trúc BN + năm sinh + số ngẫu nhiên
patient_id = (f'BN{birth_year}{random_number}')
# in thẻ bệnh nhân
print(f'mã bệnh nhân: {patient_id}')
print(f'tên: {patient_name}--{type(patient_name)}')
print(f'giới tính: {gender}--{type(gender)}')
print(f'năm sinh: {birth_year}--{type(birth_year)}')
print(f'điện thoại: {phone_number}--{type(phone_number)}')
print(f'email: {email}--{type(email)}')
print(f'triệu chứng: {symptom}--{type(symptom)}')
print(f'chi phí: {medical_fee} VND --{type(medical_fee)}')