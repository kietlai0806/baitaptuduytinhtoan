#Bai 1
toan, ly, hoa, anh = input().split()
toan = int(toan)
ly = int(ly)
hoa = int(hoa)
anh = int(anh)
diem_trung_binh = (toan + ly + hoa + anh) / 4
if diem_trung_binh >= 9.0:
  print("Xuất sắc")
elif diem_trung_binh >= 8.5:
  print("Giỏi")
elif diem_trung_binh >= 7.0:
  print("Khá")
elif diem_trung_binh >= 5.5:
  print("Trung bình")
else:
    print("Yếu")
so_diem_4 = 0
for diem in (toan, ly, hoa, anh):
  if diem <= 4:
    so_diem_4 += 1;
print("Số điểm dưới 4:", so_diem_4)

#Bai2
chieu_cao, can_nang = input().split()
chieu_cao = float(chieu_cao)
can_nang = float(can_nang)
BMI = round((can_nang / ((chieu_cao)**2)), 2)
print("BMI của bạn:", BMI)
if BMI >= 30:
  print("Phân loại: Béo phì")
elif 25 <= BMI <= 30:
  print("Phân loại: Thừa cân")
elif 18.5 <= BMI < 25:
  print("Phân loại: Bình thường")
else:
  print("Phân loại: Thiếu cân")

 #Bai3
so_luong_mat_hang = input("Nhập số lượng mặt hàng: ")
so_mat_hang = int(so_luong_mat_hang)
thanh_tien = 0
for i in range(so_mat_hang):
  ten_mat_hang, so_luong, don_gia = input().split()
  so_luong = int(so_luong)
  don_gia = int(don_gia)
  thanh_tien = so_luong * don_gia + thanh_tien
if thanh_tien >= 100:
  thanh_tien = thanh_tien * 0.9
  print("Bạn được giảm giá 10%")
  print("Thành tiền: ", thanh_tien)
else:
  print(f"Thành tiền: {thanh_tien}")