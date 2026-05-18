'''print(' -- HỆ THỐNG TIẾP NHẬN BỆNH NHÂN --- ');
name_patient = input('Nhập tên bệnh nhân: ');
age = int(input('Mời bạn nhập tuổi: '));
symptom = input('Mời bạn nhập triệu chứng bệnh: ');

print(' -- PHIẾU KHÁM BỆNH --- ');
print('Tên bệnh nhân:', symptom);
print('Tuổi:', name_patient);
print('Triệu chứng:', age);
'''

# code trên lỗi do để nhầm tên biến vào ô thông tin của nhau khiến người dùng đọc thông tin sẽ cực kì khó hiểu
# sửa lại:


print(' -- HỆ THỐNG TIẾP NHẬN BỆNH NHÂN --- ')
name_patient = input('Nhập tên bệnh nhân: ')
age = int(input('Mời bạn nhập tuổi: '))
symptom = input('Mời bạn nhập triệu chứng bệnh: ')

print(' -- PHIẾU KHÁM BỆNH --- ')
print('Tên bệnh nhân:', name_patient)
print('Tuổi:', age)
print('Triệu chứng:', symptom)
