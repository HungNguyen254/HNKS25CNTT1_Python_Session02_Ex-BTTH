import sys
patient_name = input('Nhập tên bệnh nhân: ')
if patient_name == '':
    print('Tên không được để trống')
    sys.exit()

year_of_birth = int(input('Nhập năm sinh bệnh nhân: '))
if year_of_birth < 1900 or year_of_birth > 2026:
    print('Năm sinh không hợp lệ')
    sys.exit()

sick_day = int(input('Nhập số ngày bị bệnh: '))
if sick_day < 0:
    print('Số ngày bệnh không được âm')
    sys.exit()

heat_body = float(input('Nhập nhiệt độ cơ thể bệnh nhân(°C): '))
if heat_body < 30 or heat_body > 45:
    print('Nhiệt độ cơ thể không hợp lệ')
    sys.exit()
    
price = float(input('Nhập chi phí khám: '))
if price < 0:
    print('chi phí khám không được âm')
    sys.exit()

patient_age = 2026 - year_of_birth
surcharge = price * 0.1
total_price = price + surcharge
patient_status = ''
priority_level = ''
price_status = ''
if heat_body > 38 and sick_day > 3:
    patient_status = 'Nguy hiểm'
elif heat_body > 38:
    patient_status = 'Sốt cao'
elif heat_body > 37.5:
    patient_status = 'Sốt nhẹ'
else:
    patient_status = 'Bình thường'

if patient_status == 'Nguy hiểm':
    if patient_age > 60:
        priority_level = 'Nguy hiểm'
    else:
        priority_level = 'Ưu tiên cao'
else:
    priority_level = 'Bình thường'

if total_price > 500000:
    price_status = 'Cao'
else:
    price_status = 'Thấp'
print('--Kết quả--')
print(f'tên: {patient_name}')
print(f'Tuổi: {patient_age}')
print(f'Nhiệt độ: {heat_body}')
print(f'Số ngày bệnh: {sick_day}')

print(f'Tình trạng: {patient_status}')
print(f'Mức độ ưu tiên: {priority_level}')

print(f'Tổng chi phí: {total_price}')
print(f'Mức chi phí: {price_status}')

    
