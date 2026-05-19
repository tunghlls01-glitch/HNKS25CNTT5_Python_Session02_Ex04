# phân tích 
# - input: nhập tuổi(int), huyết áp(int), đường huyết(int)
# - output: Trường hợp 
# Giải pháp 1: Gộp điều kiện (Flat Logic)
# ưu điểm code ngắn, dễ viết, nhược điểm khó biết bệnh nhân trượt điều kiện nào
# Giải pháp 2: Điều kiện lồng nhau (Nested If)
# ưu điểm thông báo chi tiết, dễ debug, nhược điểm dài, khó đọc.
# lựa chọn giải pháp 2:
# vì cần thông báo, cần biết chính xác điều kiện nào không đạt.

# code
age = int(input("Nhập tuổi bệnh nhân: "))
blood_pressure = int(input("Nhập huyết áp tâm thu: "))
blood_sugar = int(input("Nhập đường huyết: "))
if age < 0 or blood_pressure < 0 or blood_sugar < 0:
    print("Dữ liệu nhập vào không hợp lệ")
else:
    if age < 75: 
        if blood_pressure >= 90 and blood_pressure <= 140:
            if blood_sugar < 150:
                print("ĐỦ ĐIỀU KIỆN PHẪU THUẬT")
            else:
                print("TỪ CHỐI PHẪU THUẬT")
                print("Lý do: Đường huyết quá cao")
        else:
            print("TỪ CHỐI PHẪU THUẬT")
            print("Lý do: Huyết áp không nằm trong giới hạn an toàn")
    else:
        print("TỪ CHỐI PHẪU THUẬT")
        print("Lý do: Tuổi vượt quá giới hạn cho phép")
